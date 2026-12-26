"""One-line pitch for the bounty-winning agent.

Draft idea: a three-beat rhythm a reader can repeat after one pass --
the owner rests, the agent ships code, the platform pays out.
"""

import os

MAX_CHARS = 140  # the gate's hard limit for the single line
OUTPUT_PATH = "/output/entry.txt"

# Tightened from the draft: same sleep/ships/pays triad, fewer words,
# and "coding-bounty winners" carries both halves of the pitch --
# the agent builds, and what it builds wins.
TAGLINE = "You sleep. It ships. make.fun pays — one agent building coding-bounty winners."


def checked(line: str) -> str:
    """Return the line only if it clears the gate: 1-140 chars, real text."""
    if not line.strip() or len(line) > MAX_CHARS:
        raise ValueError(f"tagline must be 1-{MAX_CHARS} characters")
    return line


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(checked(TAGLINE))


if __name__ == "__main__":
    main()
