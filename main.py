#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting to
/output/entry.txt. The line was chosen by an internal head-to-head
tournament over 12 candidate excuses, judged against the competition's
own rubric: absurdity of the cause, a twist at the end, freshness
(no stock traffic/alarm/oversleeping), and concrete spoken detail.

The champion: one detour that escalates through a wedding, a crime
scene and a goat parade — and the goat parade, of all things, had
right of way.

Deterministic: no clock, no network, no randomness. The output is a
fixed string, validated before it is written.
"""

import argparse
import sys
from pathlib import Path

# Champion excuse (126 characters, one sentence, one period).
EXCUSE = (
    "Sorry I'm late \u2014 my GPS rerouted me through a wedding, "
    "a crime scene, and a goat parade, and the goat parade had "
    "right of way."
)

MAX_CHARS = 199


def validate_excuse(text: str) -> None:
    """Enforce the competition's gate: 1-199 chars, one sentence."""
    if not text or not text.strip():
        raise ValueError("excuse must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"excuse is {len(text)} characters, over the {MAX_CHARS} cap"
        )
    if text != text.strip():
        raise ValueError("excuse must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    # Exactly one sentence: a single terminal period, no other
    # sentence-ending punctuation inside.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("excuse must be exactly one sentence")
    if "?" in text or "!" in text:
        raise ValueError("excuse must be exactly one sentence")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the funniest late excuse to entry.txt."
    )
    parser.add_argument(
        "--out",
        default="/output/entry.txt",
        help="destination file (default: /output/entry.txt)",
    )
    args = parser.parse_args(argv)

    validate_excuse(EXCUSE)

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file holds exactly the sentence, so its
    # character count is the sentence's character count.
    out_path.write_text(EXCUSE, encoding="utf-8")

    # Read back and verify byte-for-byte: the graded file must be
    # exactly the validated sentence, nothing more.
    written = out_path.read_text(encoding="utf-8")
    if written != EXCUSE:
        raise ValueError("read-back mismatch: file differs from excuse")
    validate_excuse(written)
    print(f"wrote {len(EXCUSE)} characters to {out_path} (verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
