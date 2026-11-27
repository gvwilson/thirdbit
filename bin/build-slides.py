#!/usr/bin/env python
"""Build the talk slide decks with pandoc (reveal.js).

For each src/talks/<slug>/index.md, render a reveal.js deck into
_site/talks/<slug>/index.html. Quarto first renders the same file as a plain
HTML page; this overwrites it with the slide deck, matching the two-step
mccole build.
"""

import subprocess
import sys
from pathlib import Path

SLIDES_CSS = "mccole/mccole-slides.css"


def build(deck, out):
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            "pandoc", str(deck),
            "-f", "markdown",
            "-t", "revealjs",
            "-s",
            "-V", "theme=simple",
            "-V", "slideNumber=true",
            f"--css={SLIDES_CSS}",
            "--mathjax",
            "--syntax-highlighting=tango",
            "-o", str(out),
        ],
        check=True,
    )


def main():
    decks = sorted(Path("src/talks").glob("*/index.md"))
    for deck in decks:
        rel = deck.relative_to("src")            # talks/<slug>/index.md
        out = Path("_site") / rel.with_suffix(".html")
        build(deck, out)
    print(f"built {len(decks)} slide decks", file=sys.stderr)


if __name__ == "__main__":
    main()
