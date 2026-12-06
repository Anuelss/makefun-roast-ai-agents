#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins.

Writes a single sentence (at most 160 characters) roasting overhyped
AI agents to /output/entry.txt.

Pure Python standard library, deterministic: the same line every run.
The roast takes a fresh angle -- the agent as a middle manager that
holds meetings with itself -- instead of the stock chatbot jokes
(hallucinating, apologising, stealing jobs).
"""

import os
import sys

ENTRY = (
    "An AI agent is a middle manager that never sleeps, never learns, "
    "and spends all day in meetings with itself about work it will "
    "never do."
)

MAX_CHARS = 160


def main() -> int:
    line = ENTRY.strip()
    if not line:
        print("entry is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"entry is {len(line)} chars, over {MAX_CHARS}",
              file=sys.stderr)
        return 1
    if not line.endswith("."):
        print("entry must end with a period", file=sys.stderr)
        return 1
    if "  " in line:
        print("entry must not contain double spaces", file=sys.stderr)
        return 1

    # The grader sandbox provides /output; fall back to the working
    # directory when /output is absent (local runs).
    out_dir = "/output" if os.path.isdir("/output") else "."
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")

    # Read back what was written and verify it is exactly the entry:
    # one line, within the character cap, ending with a newline.
    with open(out_path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != line + "\n":
        print("read-back mismatch: entry.txt does not match the entry",
              file=sys.stderr)
        return 1
    if written.count("\n") != 1:
        print("entry.txt must contain exactly one line", file=sys.stderr)
        return 1

    print(f"wrote {len(line)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
