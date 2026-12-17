#!/usr/bin/env python3
"""Kitchen Candle: An Inspired-by Mahogany Teakwood Recipe.

Writes a short, original DIY scented-candle recipe to a UTF-8 text
file. The blend is inspired only by the public scent notes for
Mahogany Teakwood (rich mahogany, black teakwood, dark oak and
frosted lavender); it is not, and does not claim to be, any
proprietary formula.

The entry gate expects 1-1000 characters of UTF-8 text at
``/output/entry.txt`` (or at a path given on the command line).
This module validates the text, writes it, fixes permissions and
reads it back to verify the write before reporting success.
"""

import os
import stat
import sys

# The recipe itself. Amounts are weighable and add up to one
# pourable ~202 g candle: 185 g wax + 17 g fragrance oil at a
# 9% load, with a CD-10 cotton-core wick for a 75 mm jar.
ENTRY_TEXT = """Kitchen Candle: Inspired-by Mahogany Teakwood

An original home blend from public scent notes only \u2014 rich mahogany, black teakwood, dark oak and a whisper of frosted lavender. Not the proprietary formula.

You need (one 202 g candle):
- 185 g soy-coconut wax flakes
- 17 g fragrance oil (9% load): 8 g mahogany, 5 g teakwood, 3 g dark oak, 1 g lavender
- 1 cotton-core wick, size CD-10 (for a 75 mm jar), stuck centred
- Heatproof jug, thermometer, scales

Make it:
1. Weigh the wax, melt in a bain-marie to 80\u00b0C, stirring gently. Never leave melting wax unattended.
2. Take off heat, cool to 65\u00b0C, stir in the fragrance oils for a full 2 minutes so they bind.
3. Pour slowly at 60\u00b0C into a warmed jar, tap out bubbles, keep the wick centred with a peg.
4. Cool undisturbed 24 hours, trim wick to 5 mm, then cure 7 days before first burn for best scent throw.

Burn safely: keep away from curtains and draughts, never burn more than 4 hours, and stop when 10 mm of wax remains."""

MIN_CHARS = 1
MAX_CHARS = 1000
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(text):
    """Check that ``text`` satisfies the entry gate.

    The gate requires between 1 and 1000 characters of non-blank
    UTF-8 text. Raises ``ValueError`` with a clear message when
    the text is empty, whitespace-only, or too long; otherwise
    returns the character count.
    """
    if not isinstance(text, str):
        raise ValueError("entry text must be a string")
    if not text.strip():
        raise ValueError("entry text must not be blank")
    count = len(text)
    if count < MIN_CHARS or count > MAX_CHARS:
        raise ValueError(
            "entry text must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, count)
        )
    # Ensure the text really is encodable as UTF-8.
    text.encode("utf-8")
    return count


def write_entry(path, text=ENTRY_TEXT):
    """Write ``text`` to ``path`` and verify by reading it back.

    Creates parent directories as needed, writes UTF-8, sets
    mode 0o644, then reads the file back and compares it with
    the intended text. Returns the character count written.
    """
    count = validate(text)
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        raise IOError("read-back verification failed for %s" % path)
    return count


def main(argv=None):
    """Entry point: write the recipe and print it to stdout.

    Uses ``argv[1]`` as the output path when given, otherwise
    ``/output/entry.txt``. Returns 0 on success and 1 on any
    validation or I/O error, printing the error to stderr.
    """
    args = sys.argv[1:] if argv is None else argv
    path = args[0] if args else DEFAULT_OUTPUT
    try:
        count = write_entry(path)
    except (ValueError, OSError) as error:
        print("error: %s" % error, file=sys.stderr)
        return 1
    print(ENTRY_TEXT)
    print("\n[%d characters written to %s]" % (count, path), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
