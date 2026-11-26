#!/usr/bin/env python3
"""Describe Your Ex in One Word -- make.fun entry.

An ex, summed up in a single word: not angry, not bitter, just the
plain verdict of a product past its date. One word, nothing else
attached, and the whole relationship in it.

A one-word verdict has to land on its own: no story, no context, just the date on the carton.

Writes the verdict to entry.txt in the output directory, taken from
MAKEFUN_OUTPUT_DIR (default /output) or from the first argument.
"""

import os
import sys


def verdict():
    return "Expired."


def main(argv):
    text = verdict()
    # One word only; this bounty gates entry.txt at 1-111 characters.
    if len(text.split()) != 1 or not 1 <= len(text) <= 111:
        print("entry must be exactly one word, got %r" % text,
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if len(argv) > 1:
        out_dir = argv[1]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"),
              "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
