"""Friday Ship Lie-Off entry.

Writes one line, 140 characters or fewer: the most convincing lie a
developer tells themselves right before shipping on a Friday.

The line: "Friday deploy? Rollback is easy, I wrote the steps down.
Writing them down is basically testing them."

Why it works: it opens with "Friday deploy?" so the Friday frame is
explicit in the text itself, then states the lie with total confidence
— a written rollback plan feels like a safety net. The second sentence
then confesses the self-deception in plain words: documenting the steps
is treated as equivalent to having tested them, which is exactly the
kind of reasoning a tired developer uses to justify pushing the button
on a Friday afternoon. The joke is the gap between writing and testing:
the steps were documented, never run, and that somehow feels like
proof. The line lands it in 101 characters, with the punch — "basically
testing them" — as the last three words.

Gate rule: the entry must be exactly one line of 1-140 characters.
"""

import os

ENTRY = "Friday deploy? Rollback is easy, I wrote the steps down. Writing them down is basically testing them."

assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        # Written verbatim — no trailing newline.
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
