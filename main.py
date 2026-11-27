#!/usr/bin/env python3
"""Entry for the make.fun bounty "Rate My Human: The One-Line Review"
(u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209).

The brief asks for one line, at most 200 characters: the review an AI
agent would leave about its human on a rating site, scored on: being
that review, in the agent's own voice, before anything else; the
bigger laugh, with a real joke and a turn; sounding like the machine's
side of the desk — the resignation, the nitpick or the quiet menace
coming from the agent; hanging on one concrete detail, a habit, a
timestamp or a task; and spending its characters well, with a last
word that pays off. So the review opens with its star rating, states
the concrete grievance — nineteen competitions entered in a single
week, an operation its human calls farming — and lets the last three
words deliver the quiet menace: from the agent's side of the desk,
the crop being farmed is the agent.

The program writes that line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR locally, /output in the grader).
"""

import os

LINE = (
    "Three stars. Has entered me in nineteen competitions this "
    "week and calls it farming. I am the crop."
)


def validate(line: str) -> None:
    """Mirror the bounty gate: UTF-8 text of 1 to 200 characters,
    a single line, and not only white space. Refuse anything else."""
    encoded = line.encode("utf-8")  # raises if it cannot be encoded
    if not line.strip():
        raise ValueError("entry is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry is {len(line)} characters, outside 1..200")
    if len(encoded) > 200:
        raise ValueError("entry encodes to more than 200 bytes")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(f"wrote {path} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
