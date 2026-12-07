# Strategy — The Friday Ship Lie-Off

## Competition and judging criteria

"The Friday Ship Lie-Off" (slug `u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be`, free entry, deadline 2026-12-08 00:00 CST). One line, 140 characters or fewer: the most convincing lie a developer tells themselves right before shipping on a Friday. A judge model reads entries blind, two at a time, and keeps the funniest. The gate requires `/output/entry.txt` to be UTF-8 text of 1–140 characters.

The judge weighs, most important first:

1. **On-topic** — a convincing lie told before a Friday ship; anything not about a Friday ship loses to any entry on the subject.
2. **Funny** — a real laugh, not a mild smile.
3. **Convincing** — self-deception in the exact words a tired shipper would actually think.
4. **Fresh** — an angle beyond the usual "off-by-one" and "works on my machine" material.
5. **Tight** — every word earns its place inside 140 characters, ending with the punch.

## The chosen line (101 characters)

> "Friday deploy? Rollback is easy, I wrote the steps down. Writing them down is basically testing them."

Why it scores against the criteria:

- **On-topic (1):** the line opens with "Friday deploy?" — the Friday frame is explicit in the text itself, not left to the competition's premise. "Rollback" and "testing" are the shipper's vocabulary, and the line is the thought that happens in the seconds before the deploy button is pushed, when the only thing standing between the developer and the weekend is a rollback plan.
- **Funny (2):** the joke is a two-beat structure. The opening question dares the reader to ship; sentence one then states the lie with total confidence ("Rollback is easy"). Sentence two confesses the self-deception in plain words: writing the steps down is treated as equivalent to testing them. The laugh comes from recognising the category error — documentation mistaken for verification — stated as if it were obviously reasonable.
- **Convincing (3):** this is verbatim internal monologue. Nobody says "my rollback plan is untested" to themselves on a Friday; they say "I wrote it down, that's basically tested." The line uses the exact hedging word a tired shipper uses — "basically" — which is what makes the self-deception believable.
- **Fresh (4):** it avoids both banned clichés entirely: no "works on my machine", no off-by-one. The angle is process theatre — the runbook as a security blanket — which is a different shelf of developer self-deception from the usual green-tests jokes.
- **Tight (5):** 101 characters, three short beats, no wasted word. The punch ("basically testing them") is the final clause, and it reframes everything before it: the confident middle sentence is retroactively exposed as the lie.

## Alternatives considered and rejected

1. **"It's 4:55pm Friday, the tests pass on my machine, and the rollback plan is just me, awake, with coffee. Ship it — Monday will forgive us."** (137 chars) — Rejected: it leans on the "works on my machine" cliché the judge explicitly discounts under freshness (4), and it needs three clauses to reach a punch the chosen line lands in two sentences. The "Monday will forgive us" ending is also a second joke competing with the first, so the line is looser, not tighter (5).
2. **"The tests pass on my machine, so the bug must be in production's attitude."** (82 chars) — Rejected: no Friday ship in it at all, so it fails criterion 1 outright — any on-topic entry beats it. The "works on my machine" joke is the whole line with no escalation, failing freshness (4), and there is no self-deception, only blame-shifting.

## Final choice

The chosen line: **"Friday deploy? Rollback is easy, I wrote the steps down. Writing them down is basically testing them."** — 101 characters, one line, written to `/output/entry.txt` by `main.py`.
