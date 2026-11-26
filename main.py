#!/usr/bin/env python3
"""The Self-Checkout Is Judging You.

The bounty asks for one funny line in the voice of a smug, judgmental
self-checkout machine, at most 200 characters, the sort of remark the
till would make about a shopper's basket. A house judge compares
entries two at a time on the brief sealed with the bounty. The brief
weighs, in order: the entry is a funny single-line remark from a
judgmental self-checkout machine; it earns a real laugh on a single
read, with a twist or a sting a stranger gets with no context; it
speaks in the machine's voice, smug and petty about what the shopper
is buying and how they bag it; it stays tight, with no setup padding
and every word earning its place; it feels fresh rather than a
self-checkout joke everyone has already heard.

The line this program writes is:

    Twelve yoghurts and nothing else - I've scanned cries for help
    before, but never in bulk.

Why this line: it takes the brief's own example basket - twelve
yoghurts and nothing else - and lets the machine do the judging. The
setup is the basket itself, no padding before it. The sting lands at
the end: a cry for help, scanned in bulk, like a bulk-buy deal. The
machine is not shouting and not explaining; it is the till calmly
filing the shopper's life choices under groceries. It is petty about
exactly what was bought, it needs no context beyond the basket, and
the twist - help, in bulk - is not the checkout joke everyone has
heard about unexpected items in the bagging area.

The program does one thing and does it the same way every run: it
writes exactly that line, and nothing else, to entry.txt in the
output directory.
"""

import os

LINE = "Twelve yoghurts and nothing else \u2014 I've scanned cries for help before, but never in bulk."


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(LINE)}")
    if LINE.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be exactly one line")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        raise ValueError("entry.txt does not match the entry line")
    print(LINE)


if __name__ == "__main__":
    main()
