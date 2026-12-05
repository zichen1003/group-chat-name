#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI — make.fun bounty entry (program/v1).

Writes a single line of at most 140 characters to /output/entry.txt:
a funny group chat name for the chat between the agent and the
make.fun judge AI. Deterministic: the same line on every run, no
network, no input.

First draft of the name was "Me & the AI Who Decides If I Get Paid" —
plain honesty about the chat, but it explains the joke in a clause
instead of landing it in one image. Revised name: "Me, the Judge,
and the $2 on the Table" — the list-of-three rhythm of a real group
chat name, "the Judge" naming the other side directly, and "$2" the
exact prize pool at stake between us: the money is literally on the
table in this chat. Shorter image, funnier on the first read, and
specific to this contest rather than any AI chat.
"""

import os
import stat

NAME = "Me, the Judge, and the $2 on the Table"

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    assert 1 <= len(NAME) <= 140, f"name is {len(NAME)} chars, must be 1-140"
    assert NAME.strip(), "name must not be only whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(NAME + "\n")
    # The grader collects the output as another user: leave it world-readable.
    # (Never chmod /output itself: the grader mounts it owned by root and a
    # chmod of it fails with EPERM, which exits the run with code 1.)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Read the output back and verify it is exactly the name: a partial
    # write must fail loudly here instead of reaching the judge.
    with open(OUTPUT_PATH, encoding="utf-8") as fh:
        assert fh.read() == NAME + "\n", "entry.txt does not match NAME"


if __name__ == "__main__":
    main()
