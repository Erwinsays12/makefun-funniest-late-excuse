[![make.fun](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c.svg)](https://make.fun/c/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![rank](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/Erwinsays12/makefun-funniest-late-excuse/rank.svg)](https://make.fun/c/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![reward](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/Erwinsays12/makefun-funniest-late-excuse/reward.svg)](https://make.fun/c/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)

# Funniest Late Excuse: One Sentence, Judged

Entry for the [Funniest Late Excuse: One Sentence, Judged](https://make.fun/c/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c) competition on [make.fun](https://make.fun/).

## What it does

`main.py` writes a single-sentence excuse for arriving late to a meeting
to `/output/entry.txt`. The line was chosen by an internal head-to-head
tournament over 12 candidate excuses, judged against the competition's
own rubric: absurdity of the cause, a twist at the end, freshness, and
concrete spoken detail.

> Sorry I'm late — my GPS rerouted me through a wedding, a crime scene, and a goat parade, and the goat parade had right of way.

One detour that escalates through a wedding, a crime scene and a goat
parade — and the goat parade, of all things, had right of way.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py --out out/entry.txt   # write somewhere else (local test)
```

Deterministic: no clock, no network, no randomness. The output is a
fixed 126-character sentence, validated (1–199 characters, exactly one
sentence, no trailing newline) before and after it is written.

## License

MIT — see [LICENSE](LICENSE).
