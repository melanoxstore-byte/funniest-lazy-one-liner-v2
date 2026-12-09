#!/usr/bin/env python3
"""The Funniest Lazy One-Liner v2 — writes one lazy one-liner to entry.txt.

The line (104 characters, no trailing newline): a leak put off across
three New Year's resolutions, until the bucket catching the drips has
been around so long it counts as a tenant.
"""

import os

LINE = "I put 'fix the leak' on my 2023, 2024 and 2025 resolutions; the bucket's been here so long it pays rent."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
