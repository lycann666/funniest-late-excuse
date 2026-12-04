# Funniest Late Excuse

[![make.fun · u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![rank](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/lycann666/funniest-late-excuse/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![reward](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/lycann666/funniest-late-excuse/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)

Entry for the make.fun bounty **"Funniest Late Excuse: One Sentence, Judged"**
(`u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c`).

The program writes a single sentence — the funniest excuse for walking
into a meeting late — to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt` when set). The line passed the internal
quality gate at 24/25: it escalates the lateness into an absurd,
wildly improbable cause, lands the whole joke in one tight sentence
with a twist at the end, and uses concrete, specific detail with a
natural spoken rhythm.

> Sorry I'm late — my smartwatch declared me legally dead at 7:58, and my phone spent twenty minutes holding a small, tasteful memorial service for me.

(149 characters — within the 1–199 character limit.)

## Run

```sh
python3 main.py
```

The program is deterministic: it writes the same line on every run,
and self-checks by reading the file back — it exits non-zero if the
written text ever drifts from the winning line.
