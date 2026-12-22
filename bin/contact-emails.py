#!/usr/bin/env python3
"""Extract the people you have sent email to from Thunderbird's archives.

Scans the active Thunderbird profile's Mail and ImapMail mbox files for
outbound messages (those whose From address matches one of your Thunderbird
identities), extracts the To recipients, and writes a CSV with columns
name, email, year, count. Cc, Bcc, and other fields are ignored.

Grouping is by exact (lowercased) email address and message year; the name
is the most common display name seen for that address. Messages are
deduplicated by Message-ID because Thunderbird can keep the same sent
message in both Sent and the yearly Archives folders.

Usage:
    python3 bin/contact-emails.py [OUTPUT]

OUTPUT defaults to contact-emails.csv. The CSV contains personal contact
information; keep it out of version control.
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
from collections import Counter, defaultdict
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

PARSER = email.parser.BytesParser(policy=email.policy.default)
YEAR_RE = re.compile(r"\b(?:19|20)\d{2}\b")
PREF_RE = re.compile(
    r'user_pref\("mail\.identity\.[^"]+\.useremail",\s*"([^"]+)"\);'
)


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


def read_identities(profile):
    """Read the user's own email addresses from Thunderbird's prefs.js."""
    prefs = profile / "prefs.js"
    try:
        text = prefs.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return set()
    return {
        match.group(1).strip().lower()
        for match in PREF_RE.finditer(text)
        if match.group(1).strip()
    }


def is_excluded_folder(name):
    """Return True for folders that should not contribute outbound mail."""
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


def iter_message_headers(path):
    """Yield (header_bytes, separator_line) for each message in an mbox."""
    with path.open("rb") as handle:
        headers = None
        separator = b""
        for line in handle:
            if line.startswith(b"From "):
                if headers is not None and headers:
                    yield b"".join(headers), separator
                headers = []
                separator = line.rstrip(b"\r\n")
            elif headers is not None:
                if line in (b"\n", b"\r\n"):
                    yield b"".join(headers), separator
                    headers = None
                else:
                    headers.append(line)
        if headers:
            yield b"".join(headers), separator


def header_strings(msg, name):
    """Return decoded string values for a header."""
    return [str(value) for value in msg.get_all(name, [])]


def fallback_key(msg):
    """Build a deduplication key for messages without a Message-ID."""
    parts = [
        "|".join(header_strings(msg, name))
        for name in ("From", "To", "Date", "Subject", "In-Reply-To", "References")
    ]
    digest = hashlib.blake2b(
        "\0".join(parts).encode("utf-8", "replace"), digest_size=16
    ).hexdigest()
    return "nohash:" + digest


def message_year(msg, separator):
    """Return the Date header's year, falling back to the mbox separator."""
    date_header = msg.get("Date")
    if date_header:
        try:
            parsed = email.utils.parsedate_to_datetime(str(date_header))
            if parsed is not None:
                return parsed.year
        except (TypeError, ValueError, OverflowError):
            pass
    years = YEAR_RE.findall(separator.decode("utf-8", "replace"))
    return int(years[-1]) if years else None


def best_name(counter):
    """Return the most common non-empty name, breaking ties alphabetically."""
    if not counter:
        return ""
    return sorted(counter.items(), key=lambda item: (-item[1], item[0].casefold()))[0][0]


def scan(profile, own_addresses, quiet=False):
    """Scan mbox files and aggregate recipient counts."""
    counts = Counter()  # (email, year) -> outbound message count
    names = defaultdict(Counter)  # (email, year) -> display name counts
    all_names = defaultdict(Counter)  # email -> display name counts
    seen = set()
    stats = Counter()
    stats["mailboxes"] = 0

    for path in find_mboxes(profile):
        stats["mailboxes"] += 1
        relative = path.relative_to(profile)
        if not quiet:
            size_mb = path.stat().st_size / (1024 * 1024)
            print(f"scanning {relative} ({size_mb:.1f} MB)", file=sys.stderr, flush=True)
        try:
            for raw_headers, separator in iter_message_headers(path):
                stats["messages"] += 1
                try:
                    msg = PARSER.parsebytes(raw_headers)
                except Exception:
                    stats["parse_errors"] += 1
                    continue

                from_pairs = email.utils.getaddresses(header_strings(msg, "From"))
                from_addresses = {
                    address.strip().lower()
                    for _, address in from_pairs
                    if address.strip()
                }
                if not (from_addresses & own_addresses):
                    continue

                stats["outbound"] += 1
                message_id = str(msg.get("Message-ID", "")).strip().lower()
                key = message_id if message_id else fallback_key(msg)
                if key in seen:
                    stats["duplicates"] += 1
                    continue
                seen.add(key)
                stats["outbound_unique"] += 1

                year = message_year(msg, separator)
                if year is None:
                    stats["no_year"] += 1
                    continue

                to_pairs = email.utils.getaddresses(header_strings(msg, "To"))
                if not to_pairs:
                    stats["no_to"] += 1
                    continue

                this_message = set()
                for display_name, address in to_pairs:
                    address = address.strip().lower()
                    if not address or "@" not in address:
                        continue
                    if address in own_addresses or address in this_message:
                        continue
                    this_message.add(address)
                    counts[(address, year)] += 1
                    stats["recipient_hits"] += 1

                    display_name = re.sub(r"\s+", " ", display_name).strip().strip('"').strip()
                    if display_name and display_name.lower() != address:
                        names[(address, year)][display_name] += 1
                        all_names[address][display_name] += 1
        except OSError as exc:
            print(f"warning: could not read {relative}: {exc}", file=sys.stderr)
            stats["read_errors"] += 1

    return counts, names, all_names, stats


def write_csv(output, counts, names, all_names):
    """Write the recipient rows and return them."""
    rows = []
    for (address, year), count in counts.items():
        name = best_name(names.get((address, year))) or best_name(all_names.get(address))
        rows.append((name, address, year, count))
    rows.sort(key=lambda row: (row[2], -row[3], row[1], row[0]))
    with open(output, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["name", "email", "year", "count"])
        writer.writerows(rows)
    return rows


def parse_args():
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Create a CSV of people emailed from Thunderbird's mbox archives."
    )
    parser.add_argument(
        "output",
        nargs="?",
        default="contact-emails.csv",
        help="CSV file to write (default: %(default)s)",
    )
    parser.add_argument(
        "--profile",
        type=Path,
        help="Thunderbird profile directory (default: auto-detect)",
    )
    parser.add_argument(
        "--me",
        action="append",
        default=[],
        metavar="ADDRESS",
        help="own email address (repeatable); overrides prefs.js identities",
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
    root = thunderbird_root()
    profile = opts.profile or find_profile(root)
    if profile is None or not profile.is_dir():
        sys.exit(f"Could not find a Thunderbird profile under {root}; use --profile.")

    if opts.me:
        own_addresses = {address.strip().lower() for address in opts.me if address.strip()}
    else:
        own_addresses = read_identities(profile)
    if not own_addresses:
        sys.exit("Could not find your email identities in prefs.js; use --me ADDRESS.")

    counts, names, all_names, stats = scan(profile, own_addresses, quiet=opts.quiet)
    rows = write_csv(opts.output, counts, names, all_names)

    if not opts.quiet:
        years = sorted({row[2] for row in rows})
        print(f"profile: {profile}", file=sys.stderr)
        print(f"identities: {', '.join(sorted(own_addresses))}", file=sys.stderr)
        print(f"mailboxes: {stats['mailboxes']}", file=sys.stderr)
        print(f"messages scanned: {stats['messages']}", file=sys.stderr)
        print(
            f"outbound messages: {stats['outbound']} "
            f"({stats['outbound_unique']} after deduplication; "
            f"{stats['duplicates']} duplicates skipped)",
            file=sys.stderr,
        )
        print(f"recipient hits: {stats['recipient_hits']}", file=sys.stderr)
        print(
            f"rows: {len(rows)} ({len({row[1] for row in rows})} unique email addresses)",
            file=sys.stderr,
        )
        if years:
            print(f"years: {years[0]}-{years[-1]}", file=sys.stderr)
        for key in ("no_year", "no_to", "parse_errors", "read_errors"):
            if stats.get(key):
                print(f"{key}: {stats[key]}", file=sys.stderr)
        print(f"wrote {opts.output}", file=sys.stderr)


if __name__ == "__main__":
    main()
