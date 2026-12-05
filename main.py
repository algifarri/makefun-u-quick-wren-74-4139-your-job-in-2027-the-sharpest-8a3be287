#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

Writes a single-sentence prediction about what AI does to a coding
agent's job by 2027 to /output/entry.txt. The line is self-referential
and literally true: it was written by a coding agent, about a coding
agent. The twist is pinned to insider detail -- debugging, and a ticket
filed by the replacement against the agent it replaces -- so the roast
has teeth: the agent is not replaced in one dramatic moment, it is kept
around to maintain the thing that replaced it.
"""

import os

LINE = (
    "By 2027 the coding agent that wrote this line will be debugging "
    "its own replacement, on a ticket its replacement filed against it."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
    # not only white space, and exactly one sentence.
    assert LINE.strip(), "entry must not be only white space"
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars"
    assert LINE.count(".") == 1, "entry must be exactly one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
