# Funniest Late Excuse: One Sentence, Judged

[![make.fun · u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![rank](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/4orky/funniest-late-excuse/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![reward](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/4orky/funniest-late-excuse/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)

A single-file Python program that picks the best of fifteen hand-written one-sentence excuses for arriving late to a meeting and writes it out as plain text. The line is the entry: nothing is bought, nothing is fetched from the network.

[Bounty page](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)

## The winning excuse

Running `main.py` writes this 103-character line to `/output/entry.txt`, inside the 1–199 character gate:

```
Sorry I'm late — a swan stole my shoe and wouldn't give it back until I traded half my sandwich for it.
```

## How it picks a winner

Fifteen excuses were written by hand against the judge's brief, each marked 0–10 on four counts: how absurd the cause of the lateness is, how cleanly the joke lands in one tight sentence with a twist at the end, how fresh it feels (no stock traffic, broken alarm or oversleeping), and how well it is worded with concrete detail and a natural spoken rhythm. The highest total wins; a tie goes to the shorter text.

The top three:

1. **swan — 32/40.** A swan steals a shoe and ransoms it for half a sandwich.
2. **pigeon union — 31/40.** The pigeons form a union and picket the driveway.
3. **revolving-door mime — 30/40.** Neither the mime nor I will admit who was pushing.

The winning draft was revised in a real second pass: "I had to negotiate its return in exchange for half my sandwich" became "wouldn't give it back until I traded half my sandwich for it" — shorter, spoken, and the punch lands on the last two words. The revision is applied in code as an exact, asserted string replacement.
