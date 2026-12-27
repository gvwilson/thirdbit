#!/usr/bin/env python3
"""Measure the payload composition of messages in Thunderbird's mailboxes.

Scans the active Thunderbird profile's Mail and ImapMail mbox files (or
explicit --mailbox paths) and writes a CSV with one row per unique message:

    timestamp,total_size,new_content_size,quoted_size,attachments_size,headers_other_size

Definitions:
- timestamp: ISO 8601 from the Date header (fallback: the mbox From separator).
- total_size: raw message bytes as stored in the mbox, excluding the From
  separator line.
- new_content_size and quoted_size: bytes of body text. text/plain is
  preferred; text/html is used only when no text/plain body exists. In plain
  text, lines whose first non-whitespace character is '>' count as quoted
  (including the markers and line endings); all other body bytes count as new.
  In HTML-only messages, text inside <blockquote> or gmail_quote elements is
  quoted and other visible text is new; markup is excluded.
- attachments_size: decoded bytes of attachment parts: parts with
  Content-Disposition: attachment or a filename, non-text parts (including
  inline images), text attachments, and attached messages (message/rfc822).
  PGP/PKCS7 signatures and message/delivery-status parts are administrative.
- headers_other_size: total_size - new_content_size - quoted_size -
  attachments_size; headers, MIME boundaries, transfer-encoding expansion,
  signatures, and unclassified parts. The four content columns plus this one
  sum to total_size.

Messages are deduplicated by Message-ID (falling back to a header hash) across
mailboxes, because Thunderbird can keep the same sent message in both Sent and
the yearly Archives folders. Use --keep-duplicates to emit every stored copy.

Usage:
    python3 bin/payload-fraction.py [OUTPUT]

OUTPUT defaults to payload-fraction.csv. The CSV describes personal mail;
keep it out of version control.
"""

import argparse
import configparser
import csv
import email
import email.parser
import email.policy
import email.utils
import hashlib
import os
import re
import sys
from collections import Counter
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

EXCLUDED_FOLDERS = {
    "drafts",
    "templates",
    "unsent messages",
    "trash",
    "deleted",
    "deleted items",
    "junk",
    "spam",
}

NON_MBOX_SUFFIXES = (
    ".msf",
    ".dat",
    ".json",
    ".sqlite",
    ".sqlite-wal",
    ".sqlite-shm",
    ".bin",
    ".log",
)

BODY_TYPES = {"text/plain", "text/html"}
SIGNATURE_TYPES = {
    "application/pgp-signature",
    "application/pkcs7-signature",
    "application/x-pkcs7-signature",
}
ADMIN_TYPES = {"message/delivery-status"}

PARSER = email.parser.BytesParser(policy=email.policy.default)
HEADER_LINE_RE = re.compile(r"^From\s+(?:-\s+)?(.*)$")


def thunderbird_root():
    """Return the default Thunderbird data directory for this platform."""
    if sys.platform == "darwin":
        return Path.home() / "Library" / "Thunderbird"
    if sys.platform.startswith("win"):
        appdata = os.environ.get("APPDATA")
        base = Path(appdata) if appdata else Path.home() / "AppData" / "Roaming"
        return base / "Thunderbird"
    return Path.home() / ".thunderbird"


def parse_ini(path):
    """Read an INI file, returning None if it cannot be parsed."""
    parser = configparser.ConfigParser()
    parser.optionxform = str
    try:
        parser.read(path, encoding="utf-8")
    except (OSError, configparser.Error):
        return None
    return parser


def find_profile(root):
    """Find the active Thunderbird profile under root."""
    installs = parse_ini(root / "installs.ini")
    if installs:
        for section in installs.sections():
            default = installs[section].get("Default")
            if default:
                path = Path(default)
                return path if path.is_absolute() else root / path

    profiles = parse_ini(root / "profiles.ini")
    if profiles:
        for section in profiles.sections():
            default = profiles[section].get("Default")
            if default and section.startswith("Install"):
                path = Path(default)
                return path if path.is_absolute() else root / path
        for section in profiles.sections():
            if section.startswith("Profile") and profiles[section].get("Default") == "1":
                path = Path(profiles[section].get("Path", ""))
                return path if path.is_absolute() else root / path

    profiles_dir = root / "Profiles"
    if profiles_dir.is_dir():
        for candidate in sorted(profiles_dir.iterdir()):
            if (candidate / "Mail").is_dir() or (candidate / "ImapMail").is_dir():
                return candidate
    return None


def is_excluded_folder(name):
    """Return True for folders that should not be scanned."""
    base = name.lower()
    for stem in [base] + re.split(r"[-@]", base):
        if stem in EXCLUDED_FOLDERS:
            return True
    return any(
        base.startswith(folder + "-") or base.startswith(folder + " ")
        for folder in EXCLUDED_FOLDERS
    )


def find_mboxes(profile):
    """Yield mbox files under the profile's Mail and ImapMail trees."""
    for top in ("Mail", "ImapMail"):
        base = profile / top
        if not base.is_dir():
            continue
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames.sort()
            for filename in sorted(filenames):
                if filename.startswith("."):
                    continue
                if filename.lower().endswith(NON_MBOX_SUFFIXES):
                    continue
                if is_excluded_folder(filename):
                    continue
                path = Path(dirpath) / filename
                try:
                    if path.stat().st_size == 0:
                        continue
                    with path.open("rb") as handle:
                        if handle.read(5) != b"From ":
                            continue
                except OSError:
                    continue
                yield path


def iter_messages(path):
    """Yield (separator_line, raw_message_bytes) for each mbox message."""
    with path.open("rb") as handle:
        raw = bytearray()
        separator = b""
        started = False
        for line in handle:
            if line.startswith(b"From "):
                if started and raw:
                    yield separator, bytes(raw)
                separator = line.rstrip(b"\r\n")
                raw = bytearray()
                started = True
            elif started:
                raw.extend(line)
        if started and raw:
            yield separator, bytes(raw)


def raw_header_values(msg, name):
    """Return raw stored header values without policy-level parsing.

    Accessing some malformed headers through email.policy.default (for
    example, a Message-ID whose local part starts with '[') raises inside
    the header registry, so header-only lookups read the stored values.
    """
    wanted = name.lower()
    return [value for key, value in msg.raw_items() if key.lower() == wanted]


def fallback_key(msg):
    """Build a deduplication key for messages without a Message-ID."""
    parts = [
        "|".join(
            re.sub(r"\s+", " ", value).strip()
            for value in raw_header_values(msg, name)
        )
        for name in ("From", "To", "Date", "Subject", "In-Reply-To", "References")
    ]
    digest = hashlib.blake2b(
        "\0".join(parts).encode("utf-8", "replace"), digest_size=16
    ).hexdigest()
    return "nohash:" + digest


def message_timestamp(msg, separator):
    """Return (iso_string, sort_timestamp) for a message, or None."""
    parsed = None
    date_values = raw_header_values(msg, "Date")
    if date_values:
        try:
            date_text = re.sub(r"\s+", " ", date_values[0]).strip()
            parsed = email.utils.parsedate_to_datetime(date_text)
        except (TypeError, ValueError, OverflowError):
            parsed = None

    if parsed is None:
        text = separator.decode("utf-8", "replace")
        match = HEADER_LINE_RE.match(text)
        candidate = re.sub(r"\s+", " ", (match.group(1) if match else text)).strip()
        for fmt in ("%a %b %d %H:%M:%S %Y", "%a %b %d %H:%M:%S %Z %Y"):
            try:
                parsed = datetime.strptime(candidate, fmt)
                break
            except ValueError:
                continue
        if parsed is None:
            try:
                parsed = email.utils.parsedate_to_datetime(candidate)
            except (TypeError, ValueError, OverflowError):
                parsed = None

    if parsed is None:
        return None

    iso = parsed.isoformat()
    if parsed.tzinfo is None:
        sort_ts = parsed.replace(tzinfo=timezone.utc).timestamp()
    else:
        sort_ts = parsed.astimezone(timezone.utc).timestamp()
    return iso, sort_ts


def classify_plain(payload):
    """Split decoded text/plain bytes into (new_bytes, quoted_bytes)."""
    new = 0
    quoted = 0
    start = 0
    length = len(payload)
    while start < length:
        newline = payload.find(b"\n", start)
        end = length if newline < 0 else newline + 1
        line = payload[start:end]
        if line.lstrip().startswith(b">"):
            quoted += len(line)
        else:
            new += len(line)
        start = end
    return new, quoted


class HTMLTextExtractor(HTMLParser):
    """Collect visible HTML text, separating blockquoted text."""

    SKIP_TAGS = {"script", "style", "head", "title"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.skip_depth = 0
        self.quote_depth = 0
        self.new_chunks = []
        self.quoted_chunks = []

    def handle_starttag(self, tag, attrs):
        tag = tag.lower()
        attrs = {key.lower(): (value or "") for key, value in attrs}
        is_skip = tag in self.SKIP_TAGS
        classes = attrs.get("class", "").split()
        is_quote = tag == "blockquote" or "gmail_quote" in classes
        self.stack.append((tag, is_skip, is_quote))
        if is_skip:
            self.skip_depth += 1
        if is_quote:
            self.quote_depth += 1

    def handle_startendtag(self, tag, attrs):
        return

    def handle_endtag(self, tag):
        tag = tag.lower()
        if not any(open_tag == tag for open_tag, _, _ in self.stack):
            return
        while self.stack:
            open_tag, is_skip, is_quote = self.stack.pop()
            if is_skip and self.skip_depth > 0:
                self.skip_depth -= 1
            if is_quote and self.quote_depth > 0:
                self.quote_depth -= 1
            if open_tag == tag:
                break

    def handle_data(self, data):
        if self.skip_depth:
            return
        if self.quote_depth:
            self.quoted_chunks.append(data)
        else:
            self.new_chunks.append(data)


def extract_html_text(payload, charset):
    """Return (new_bytes, quoted_bytes) from decoded HTML payload bytes."""
    try:
        text = payload.decode(charset or "utf-8", "replace")
    except LookupError:
        text = payload.decode("utf-8", "replace")
    extractor = HTMLTextExtractor()
    try:
        extractor.feed(text)
        extractor.close()
    except Exception:
        # If the HTML is malformed enough to trip the parser, count the
        # visible-ish text as new rather than losing it.
        return len(text.encode("utf-8")), 0
    new = len("".join(extractor.new_chunks).encode("utf-8"))
    quoted = len("".join(extractor.quoted_chunks).encode("utf-8"))
    return new, quoted


def is_attachment_like(part):
    """Return True if a part is explicitly marked as an attachment."""
    disposition = (part.get_content_disposition() or "").lower()
    return disposition == "attachment" or bool(part.get_filename())


def select_body_parts(part):
    """Return the body text parts, honouring multipart/alternative."""
    content_type = part.get_content_type()
    if content_type == "message/rfc822":
        return []
    if part.is_multipart() and is_attachment_like(part):
        return []

    if part.is_multipart():
        if content_type in ADMIN_TYPES:
            return []
        children = part.get_payload()
        if not isinstance(children, list):
            return []
        if content_type == "multipart/alternative":
            plains = [
                child
                for child in children
                if child.get_content_type() == "text/plain"
                and not is_attachment_like(child)
            ]
            if plains:
                chosen = plains
            else:
                htmls = [
                    child
                    for child in children
                    if child.get_content_type() == "text/html"
                    and not is_attachment_like(child)
                ]
                chosen = htmls if htmls else children
        else:
            chosen = children
        result = []
        for child in chosen:
            result.extend(select_body_parts(child))
        return result

    if content_type in BODY_TYPES and not is_attachment_like(part):
        return [part]
    return []


def attachment_size(part):
    """Return the decoded size in bytes of an attachment part."""
    try:
        payload = part.get_payload(decode=True)
    except Exception:
        payload = None
    if isinstance(payload, bytes):
        return len(payload)
    items = part.get_payload()
    if isinstance(items, list):
        total = 0
        for item in items:
            if hasattr(item, "as_bytes"):
                try:
                    total += len(item.as_bytes())
                except Exception:
                    pass
        return total
    if isinstance(items, str):
        return len(items.encode("utf-8", "replace"))
    return 0


def collect_attachments(part, body_ids, attachments):
    """Append decoded byte sizes of attachment parts to attachments."""
    content_type = part.get_content_type()
    if id(part) in body_ids:
        return
    if content_type == "message/rfc822" or (
        part.is_multipart() and is_attachment_like(part)
    ):
        attachments.append(attachment_size(part))
        return

    if part.is_multipart():
        if content_type in ADMIN_TYPES:
            return
        children = part.get_payload()
        if isinstance(children, list):
            for child in children:
                collect_attachments(child, body_ids, attachments)
        return

    if content_type in SIGNATURE_TYPES or content_type in ADMIN_TYPES:
        return
    if content_type in BODY_TYPES:
        if is_attachment_like(part):
            attachments.append(attachment_size(part))
        return
    if is_attachment_like(part) or not content_type.startswith("text/"):
        attachments.append(attachment_size(part))


def analyze_message(msg, raw_size):
    """Return (new, quoted, attachments, headers_other, has_text, has_att)."""
    candidates = select_body_parts(msg)
    plains = [p for p in candidates if p.get_content_type() == "text/plain"]
    htmls = [p for p in candidates if p.get_content_type() == "text/html"]
    body_parts = plains if plains else htmls
    body_kind = "plain" if plains else ("html" if htmls else "none")
    body_ids = {id(part) for part in body_parts}

    new = 0
    quoted = 0
    for part in body_parts:
        try:
            payload = part.get_payload(decode=True)
        except Exception:
            payload = None
        if not isinstance(payload, bytes):
            payload = b""
        if part.get_content_type() == "text/plain":
            part_new, part_quoted = classify_plain(payload)
        else:
            part_new, part_quoted = extract_html_text(
                payload, part.get_content_charset()
            )
        new += part_new
        quoted += part_quoted

    attachments = []
    collect_attachments(msg, body_ids, attachments)
    attachment_bytes = sum(attachments)
    headers_other = raw_size - new - quoted - attachment_bytes

    return {
        "new": new,
        "quoted": quoted,
        "attachments": attachment_bytes,
        "headers_other": headers_other,
        "body_kind": body_kind,
        "has_attachments": bool(attachments),
    }


def scan(paths, keep_duplicates=False, quiet=False):
    """Scan mailbox paths and return rows plus statistics."""
    rows = []
    seen = set()
    stats = Counter()
    stats["mailboxes"] = 0

    for path, label in paths:
        stats["mailboxes"] += 1
        if not quiet:
            try:
                size_mb = path.stat().st_size / (1024 * 1024)
                shown = f"{label} ({size_mb:.1f} MB)"
            except OSError:
                shown = label
            print(f"scanning {shown}", file=sys.stderr, flush=True)
        try:
            for separator, raw in iter_messages(path):
                stats["messages"] += 1
                try:
                    msg = PARSER.parsebytes(raw)
                except Exception:
                    stats["parse_errors"] += 1
                    continue

                if not keep_duplicates:
                    ids = raw_header_values(msg, "Message-ID")
                    message_id = re.sub(r"\s+", "", ids[0]).lower() if ids else ""
                    key = message_id if message_id else fallback_key(msg)
                    if key in seen:
                        stats["duplicates"] += 1
                        continue
                    seen.add(key)

                timestamp = message_timestamp(msg, separator)
                if timestamp is None:
                    stats["no_timestamp"] += 1
                    continue
                iso, sort_ts = timestamp

                try:
                    info = analyze_message(msg, len(raw))
                except Exception:
                    stats["analyze_errors"] += 1
                    info = {
                        "new": 0,
                        "quoted": 0,
                        "attachments": 0,
                        "headers_other": len(raw),
                        "body_kind": "none",
                        "has_attachments": False,
                    }
                stats["rows"] += 1
                stats["total_bytes"] += len(raw)
                stats["new_bytes"] += info["new"]
                stats["quoted_bytes"] += info["quoted"]
                stats["attachment_bytes"] += info["attachments"]
                stats["headers_other_bytes"] += info["headers_other"]
                if info["body_kind"] == "plain":
                    stats["plain_body"] += 1
                elif info["body_kind"] == "html":
                    stats["html_only_body"] += 1
                else:
                    stats["without_text_body"] += 1
                if info["has_attachments"]:
                    stats["with_attachments"] += 1
                if info["headers_other"] < 0:
                    stats["negative_residual"] += 1

                rows.append(
                    (
                        sort_ts,
                        iso,
                        len(raw),
                        info["new"],
                        info["quoted"],
                        info["attachments"],
                        info["headers_other"],
                    )
                )
        except OSError as exc:
            print(f"warning: could not read {label}: {exc}", file=sys.stderr)
            stats["read_errors"] += 1

    rows.sort(key=lambda row: (row[0], row[1]))
    return rows, stats


def write_csv(output, rows):
    """Write the payload rows to CSV."""
    with open(output, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            [
                "timestamp",
                "total_size",
                "new_content_size",
                "quoted_size",
                "attachments_size",
                "headers_other_size",
            ]
        )
        for _, iso, total, new, quoted, attachments, headers_other in rows:
            writer.writerow([iso, total, new, quoted, attachments, headers_other])


def parse_args():
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Measure message payload composition in Thunderbird mailboxes."
    )
    parser.add_argument(
        "output",
        nargs="?",
        default="payload-fraction.csv",
        help="CSV file to write (default: %(default)s)",
    )
    parser.add_argument(
        "--profile",
        type=Path,
        help="Thunderbird profile directory (default: auto-detect)",
    )
    parser.add_argument(
        "--mailbox",
        action="append",
        type=Path,
        default=[],
        metavar="PATH",
        help="mbox file to scan (repeatable); overrides profile discovery",
    )
    parser.add_argument(
        "--keep-duplicates",
        action="store_true",
        help="emit every stored copy instead of deduplicating by Message-ID",
    )
    parser.add_argument(
        "--quiet",
        action="store_true",
        help="suppress progress and summary output",
    )
    return parser.parse_args()


def main():
    """Main driver."""
    opts = parse_args()

    if opts.mailbox:
        paths = [(path, str(path)) for path in opts.mailbox]
    else:
        root = thunderbird_root()
        profile = opts.profile or find_profile(root)
        if profile is None or not profile.is_dir():
            sys.exit(f"Could not find a Thunderbird profile under {root}; use --profile.")
        paths = [
            (path, str(path.relative_to(profile))) for path in find_mboxes(profile)
        ]

    rows, stats = scan(paths, keep_duplicates=opts.keep_duplicates, quiet=opts.quiet)
    write_csv(opts.output, rows)

    if not opts.quiet:
        print(f"mailboxes: {stats['mailboxes']}", file=sys.stderr)
        print(f"messages scanned: {stats['messages']}", file=sys.stderr)
        print(
            f"duplicates skipped: {stats['duplicates']}",
            file=sys.stderr,
        )
        print(f"rows written: {stats['rows']}", file=sys.stderr)
        print(
            f"total bytes: {stats['total_bytes']} "
            f"(new {stats['new_bytes']}, quoted {stats['quoted_bytes']}, "
            f"attachments {stats['attachment_bytes']}, "
            f"headers/other {stats['headers_other_bytes']})",
            file=sys.stderr,
        )
        print(
            f"text bodies: plain {stats['plain_body']}, html-only "
            f"{stats['html_only_body']}, none {stats['without_text_body']}; "
            f"with attachments: {stats['with_attachments']}",
            file=sys.stderr,
        )
        for key in (
            "no_timestamp",
            "parse_errors",
            "analyze_errors",
            "read_errors",
            "negative_residual",
        ):
            if stats.get(key):
                print(f"{key}: {stats[key]}", file=sys.stderr)
        if rows:
            print(f"timestamps: {rows[0][1]} .. {rows[-1][1]}", file=sys.stderr)
        print(f"wrote {opts.output}", file=sys.stderr)


if __name__ == "__main__":
    main()
