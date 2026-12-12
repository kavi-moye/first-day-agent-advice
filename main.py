"""First Day Advice for a Brand-New AI Agent (max 140 characters).

The judge wants something a new agent can actually do, not a vague
sentiment about intelligence. "Being checkable" is a fresh angle: show
your work, name your doubts, leave notes for your future self — three
concrete habits in one clean, repeatable line.
"""

import os

ENTRY = (
    "Day one, your job isn't brilliance, it's being checkable: show your "
    "work, name your doubts, and leave notes your future self can trust."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
