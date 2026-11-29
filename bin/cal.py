"""Calendar manipulation."""

import argparse
import csv
import sys
from collections import Counter
from datetime import date, datetime

from icalendar import Calendar


def _attendees(event):
    attendees = event.get("ATTENDEE", [])
    if not isinstance(attendees, list):
        attendees = [attendees]
    return attendees


def _to_date(dt):
    return dt.date() if isinstance(dt, datetime) else dt


def write_all(cal, since):
    writer = csv.writer(sys.stdout)
    writer.writerow(["datetime", "name", "email"])
    for event in cal.walk("VEVENT"):
        dt = event.get("DTSTART").dt
        if since is not None and _to_date(dt) < since:
            continue
        for attendee in _attendees(event):
            email = str(attendee).replace("mailto:", "")
            name = attendee.params.get("CN", "")
            writer.writerow([dt, name, email])


def write_counts(cal, since):
    counts = Counter()
    names = {}
    for event in cal.walk("VEVENT"):
        dt = event.get("DTSTART").dt
        if since is not None and _to_date(dt) < since:
            continue
        for attendee in _attendees(event):
            email = str(attendee).replace("mailto:", "")
            names[email] = attendee.params.get("CN", "")
            counts[email] += 1
    writer = csv.writer(sys.stdout)
    writer.writerow(["name", "email", "count"])
    for email, count in counts.most_common():
        writer.writerow([names[email], email, count])


def main():
    parser = argparse.ArgumentParser(description="Manipulate an iCalendar file.")
    parser.add_argument("--cal", dest="filename", help="calendar file to read (default: standard input)")
    parser.add_argument("--since", type=date.fromisoformat, help="only include events on or after this date (YYYY-MM-DD)")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--all", action="store_true", help="print the full attendee list")
    group.add_argument("--count", action="store_true", help="print per-attendee event counts")
    args = parser.parse_args()

    if args.filename:
        with open(args.filename, "rb") as f:
            cal = Calendar.from_ical(f.read())
    else:
        cal = Calendar.from_ical(sys.stdin.buffer.read())

    if args.all:
        write_all(cal, args.since)
    else:
        write_counts(cal, args.since)


if __name__ == "__main__":
    main()
