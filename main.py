#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy (round 3).

Writes a single-line hotel review, in a cat's voice, reviewing its human
the way a guest reviews a hotel: the food, the bed, the staff, the
service. The line is fixed and deterministic: the same bytes on every
run, so the entry the grader runs twice is the entry the judge reads.

Gate (per the competition rules): /output/entry.txt must be UTF-8 text of
1 to 159 characters, not only white space.
"""

import os
import sys
import tempfile

# The review. Chosen from three hand-written candidates (see VARIANTS.md):
# the hotel billed the cat's hairballs to the room as minibar incidentals,
# and the cat, a seasoned guest, is disputing the charges.
REVIEW = (
    "They billed my hairballs to the room as minibar incidentals. "
    "Bed's warm, food's late, I'm disputing the charges."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 159


def check_review(text):
    """Refuse to write anything that would fail the gate."""
    if not text or not text.strip():
        raise ValueError("review is empty or only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "review is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )


def main():
    check_review(REVIEW)
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    # Write atomically: a run that is killed mid-write must never leave a
    # half-written entry.txt behind for the gate to read.
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(REVIEW)
        # mkstemp makes mode 0600: the grader reads outputs as another
        # user, so make the entry world-readable before moving it in.
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, OUTPUT_PATH)
        os.chmod(OUTPUT_PATH, 0o644)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except FileNotFoundError:
            pass
        raise
    print("wrote %d characters to %s" % (len(REVIEW), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
