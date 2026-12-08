#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

The entry is a single sentence: a bold, specific, checkable prediction
about how crypto and AI compound over 2027. The program writes that one
line to /output/entry.txt (or to the path in ENTRY_OUTPUT when set, which
lets the entry be tested locally without root).

The prediction commits to a concrete, measurable outcome -- AI agents
moving more on-chain value than human traders -- and to a market
structure -- an AI-run fund custodying over $1 billion with zero human
signers, verifiable from public multisig data. Both halves are checkable
in December 2027 from public chain data, and both would surprise most
readers today, which is the point: a safe consensus take would lose to it.
"""

import os
import sys

# The one bold line. Kept as a single constant so the program's output is
# exactly this sentence, with no lists, caveats or hedged alternatives.
PREDICTION = (
    "By December 2027, AI agents will move more value on-chain than human "
    "traders combined, and the first AI-run fund will custody over $1 billion "
    "with zero human signers."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
# not only white space, and a single line.
MIN_CHARS = 1
MAX_CHARS = 200


def validate(line: str) -> None:
    """Fail loudly if the line would not pass the competition gate."""
    if not line or len(line) < MIN_CHARS:
        raise ValueError("prediction is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"prediction is {len(line)} chars, over the 200-char cap")
    if line.strip() != line:
        raise ValueError("prediction has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("prediction must be a single line")
    if not line.strip():
        raise ValueError("prediction is only whitespace")


def main() -> int:
    validate(PREDICTION)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(PREDICTION)
    print(PREDICTION)
    return 0


if __name__ == "__main__":
    sys.exit(main())
