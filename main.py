"""One-Sentence Moon Restaurant Review — entry program.

Writes a single-sentence review of the Moon as a restaurant to the
output location resolved in this order:
  1. $ENTRY_OUT (a file path, or a directory -> entry.txt inside it)
  2. $MAKEFUN_OUTPUT_DIR (a directory -> entry.txt inside it)
  3. /output/entry.txt
  4. ./entry.txt in the current working directory (last resort)
Stdlib only. The entry text is written byte-identical, with no trailing
newline added, and printed to stdout as well.
"""

import os
import sys

ENTRY_TEXT = (
    "The seven-course regolith menu drifts off the plate before the "
    "waiter remembers the oxygen, the bill is priced per breath, and "
    "still I'd book the window table again \u2014 three stars, bring "
    "your own air."
)


def _from_entry_out():
    """$ENTRY_OUT as a file path, or a directory holding entry.txt."""
    raw = os.environ.get("ENTRY_OUT")
    if not raw:
        return None
    if os.path.isdir(raw):
        return os.path.join(raw, "entry.txt")
    return raw


def _from_output_dir():
    """$MAKEFUN_OUTPUT_DIR as a directory holding entry.txt."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        return None
    return os.path.join(raw, "entry.txt")


def pick_destination():
    for candidate in (_from_entry_out(), _from_output_dir()):
        if candidate is not None:
            return candidate
    return "/output/entry.txt"


def _write_text(path, text):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as out_file:
        out_file.write(text)


def main():
    try:
        _write_text(pick_destination(), ENTRY_TEXT)
    except OSError:
        _write_text(os.path.join(os.getcwd(), "entry.txt"), ENTRY_TEXT)
    sys.stdout.write(ENTRY_TEXT + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
