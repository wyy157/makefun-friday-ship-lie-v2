"""The Friday Ship Lie-Off — make.fun entry.

Writes one line, 140 characters or fewer: the most convincing lie a
developer tells themselves right before shipping on a Friday.

The line: "Rollback is easy, I wrote the steps down. Writing them down
is basically the same as testing them."

Why it works: the first sentence states the lie with total confidence —
a written rollback plan feels like a safety net. The second sentence
then confesses the self-deception in plain words: documenting the steps
is treated as equivalent to having tested them, which is exactly the
kind of reasoning a tired developer uses to justify pushing the button
on a Friday. The joke is the gap between writing and testing, and the
line lands it without ever saying "Friday" — the ship context is the
whole competition's premise, and "rollback" plus "testing" is the
shipper's vocabulary.

Gate rule: the entry must be exactly one line of 1-140 characters.
"""

ENTRY = (
    "Rollback is easy, I wrote the steps down. "
    "Writing them down is basically the same as testing them."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 chars, got {len(ENTRY)}"
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        # Written verbatim — no trailing newline.
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
