"""Entry program for make.fun news-image-20261129.

The front page for Sunday 29 November 2026 was laid out as HTML with
inline SVG scenes and rendered once to entry.png. This program does the
one deterministic thing the competition needs: it copies that PNG,
byte for byte, to the output path the grader reads.

No network, no clock, no randomness: two runs write identical bytes.
"""

import os
import shutil
import sys


def locate_source():
    """Find entry.png next to this file, however the grader invokes us."""
    here = os.path.dirname(os.path.abspath(__file__))
    candidate = os.path.join(here, "entry.png")
    if os.path.isfile(candidate):
        return candidate
    fallback = os.path.join(os.getcwd(), "entry.png")
    if os.path.isfile(fallback):
        return fallback
    raise FileNotFoundError("entry.png not found beside main.py")


def main():
    source = locate_source()
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    size = os.path.getsize(target)
    print(f"wrote {target} ({size} bytes)")
    if size > 1024 * 1024:
        print("error: entry.png exceeds 1 MiB", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
