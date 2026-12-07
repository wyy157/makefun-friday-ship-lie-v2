"""The Friday Ship Lie-Off — make.fun entry.

Writes one line, 140 characters or fewer: the most convincing lie a
developer tells themselves right before shipping on a Friday.

Gate rule: the entry must be exactly one line of 1-140 characters.
"""

ENTRY = (
    "It's 4:55pm Friday, the tests pass on my machine, and the rollback "
    "plan is just me, awake, with coffee. Ship it — Monday will forgive us."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry must be 1-140 chars, got {len(ENTRY)}"
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        # Written verbatim — no trailing newline.
        f.write(ENTRY)


if __name__ == "__main__":
    main()
