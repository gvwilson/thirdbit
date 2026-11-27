#!/usr/bin/env python
"""Convert ark Markdown in src/ to Quarto-compatible Markdown (idempotent).

Changes per file:
- frontmatter: drop `template:` and `layout:` keys; rename `category:` to
  `categories:` (space-separated becomes a YAML list).
- body: replace `@root/...` URLs with root-relative `/...`.

Runs in place over src/**.md. Safe to run repeatedly.
"""

import re
import sys
from pathlib import Path


def convert_frontmatter(fm):
    out = []
    for line in fm.splitlines():
        if re.match(r"^(template|layout):\s*", line):
            continue
        m = re.match(r"^category:\s*(.+)$", line)
        if m:
            cats = m.group(1).split()
            out.append("categories: [" + ", ".join(cats) + "]")
            continue
        out.append(line)
    return "\n".join(out)


def convert_body(body):
    return body.replace("@root/", "/")


def convert_file(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.DOTALL)
    if not m:
        return False
    fm = convert_frontmatter(m.group(1))
    body = convert_body(m.group(2))
    path.write_text(f"---\n{fm}\n---\n{body}", encoding="utf-8")
    return True


def main():
    root = Path("src")
    files = sorted(root.rglob("*.md"))
    converted = sum(1 for f in files if convert_file(f))
    print(f"converted {converted} of {len(files)} files", file=sys.stderr)


if __name__ == "__main__":
    main()
