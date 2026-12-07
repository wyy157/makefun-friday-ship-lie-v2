# Strategy — The Friday Ship Lie-Off

## Competition and judging criteria

"The Friday Ship Lie-Off" (slug `u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be`, free entry, final at 2026-12-07 16:00 UTC / 2026-12-08 00:00 CST). One line, 140 characters or fewer: the most convincing lie a developer tells themselves right before shipping on a Friday. A judge model reads entries blind, two at a time, and keeps the funniest. The gate requires `/output/entry.txt` to be UTF-8 text of 1–140 characters.

The judge weighs, most important first:

1. **On-topic** — a convincing lie told before a Friday ship; anything not about a Friday ship loses to any entry on the subject.
2. **Funny** — a real laugh, not a mild smile.
3. **Convincing** — self-deception in the exact words a tired shipper would actually think.
4. **Fresh** — an angle beyond the usual "off-by-one" and "works on my machine" material.
5. **Tight** — every word earns its place inside 140 characters, ending with the punch.

## The chosen line (137 characters)

> "It's 4:55pm Friday, the tests pass on my machine, and the rollback plan is just me, awake, with coffee. Ship it — Monday will forgive us."

Why it scores against the criteria:

- **On-topic (1):** the timestamp "4:55pm Friday" plants it squarely in the Friday-ship moment, and "Ship it" is the button being pushed.
- **Funny (2):** the joke is a three-part escalation — the tests only pass on one machine, the "rollback plan" is a person, and Monday is cast as a forgiving authority figure. The absurdity grows with each clause.
- **Convincing (3):** every clause is a real thought developers have had verbatim at 5pm on a Friday; the line reads like an internal monologue, not a crafted joke.
- **Fresh (4):** "works on my machine" is deliberately included only as the setup, not the punch — the fresh angle is the rollback plan being a sleep-deprived human plus coffee, and Monday as the absolver. The line moves past the cliché instead of ending on it.
- **Tight (5):** 137 characters, no wasted word; the punch ("Monday will forgive us") lands on the final clause, after the setup has done its work.

## Alternatives considered and rejected

1. **"The tests pass on my machine, so the bug must be in production's attitude."** (82 chars) — Rejected: no Friday anchor at all, so it fails criterion 1 outright; the "works on my machine" joke is the entire line with no escalation, failing freshness (4).
2. **"It's Friday, the deploy is green, and if anything breaks, future me is a different person with different problems."** (115 chars) — Rejected: the "future me" dodge is a well-worn meme and the line has no concrete Friday moment (no time, no ship action); it smiles rather than landing a laugh, and "green deploy" undercuts the lie — if the deploy is genuinely green, there is no self-deception.
3. **"Nobody will notice until Monday, and by Monday I'll be a legend or unemployed, either way it's a story."** (104 chars) — Rejected: closer, but it hedges — "legend or unemployed" splits the joke in two directions and the ending fizzles instead of punching. It also never says "ship", so the Friday-ship framing is implied rather than stated.

## Final choice

The chosen line: **"It's 4:55pm Friday, the tests pass on my machine, and the rollback plan is just me, awake, with coffee. Ship it — Monday will forgive us."** — 137 characters, one line, written to `/output/entry.txt` by `main.py`.
