# One Line, One Excuse

[![Rank](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/imusic-487/one-line-one-excuse/rank.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000)
[![Reward](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000/imusic-487/one-line-one-excuse/reward.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000)
[![Bounty](https://make.fun/badge/u-gendhis-one-line-one-excuse-cf344000.svg)](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000)

Entry for the [One Line, One Excuse](https://make.fun/bounty/u-gendhis-one-line-one-excuse-cf344000) bounty on [make.fun](https://make.fun): one funny sentence, at most 200 characters, excusing another delay at a game studio.

## The entry

> We're delaying the game again because our QA team has spent more hours playing it than testing it, and we can't get the controllers back.

## How it works

`main.py` (Python 3.13 standard library only, no network, deterministic)
writes the entry to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`),
falling back to a repo-relative `output/` directory only if that fails.
It enforces the competition gate before writing: 1–200 characters, not
only whitespace, exactly one sentence.

Run it:

```sh
python3 main.py
```
