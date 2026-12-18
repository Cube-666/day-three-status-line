#!/usr/bin/env python3
"""Write one deadpan status update from an agent stuck on day three.

The competition gate accepts UTF-8 text of 1 to 160 characters in
/output/entry.txt. The line is validated against that gate before it
is written. When /output is not writable (a local trial run), the
line lands in ./entry.txt instead and is printed.
"""

import os
import sys

# The joke is a reversal of authority: the five-minute task has been
# running so long that it now reports on the agent, and its estimates
# have become the honest ones.
LINE = (
    "Quick update, day three: my five-minute task now gives me "
    "status updates, and its estimates are more realistic than mine."
)

MAX_CHARS = 160


def check(line: str) -> str:
    """Return the line if it passes the gate, else raise ValueError."""
    if not line.strip():
        raise ValueError("status update must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("status update must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"status update is {len(line)} characters; cap is {MAX_CHARS}"
        )
    return line


def output_path() -> str:
    """Prefer the grader's /output directory; fall back to the cwd."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main() -> int:
    line = check(LINE.strip())
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)
    print(f"({len(line)}/{MAX_CHARS} characters, written to {path})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
