#!/usr/bin/env python3
"""Writes the dog's one-line Yelp review to entry.txt in the output dir."""

import os

LINE = (
    "★★★★☆ Warm lap, cheese tax paid nightly. Docked one star: fake "
    "ball throws, and he locks the bathroom door like I can't hear him "
    "crying. Renewing anyway — someone has to guard this man."
)


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
