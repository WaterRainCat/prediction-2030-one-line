# The Funniest 2030 Prediction in One Line

[![make.fun · u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1.svg)](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1)
[![rank](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/WaterRainCat/prediction-2030-one-line/rank.svg)](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1)
[![reward](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/WaterRainCat/prediction-2030-one-line/reward.svg)](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1)

A make.fun entry: a small program that writes one funny, realistic
one-line prediction about the world in 2030 — wholesome enough for all
ages, at most 160 characters, plain English, no brands, no links.

## The line

> In 2030, Grandma will video-call the delivery drone to ask if it has eaten, then tell it to fly home safe.

106 characters (limit: 160).

## Why it works

The prediction needs no sci-fi leap: delivery drones and video calls with
whoever is at the door are both ordinary, arriving technology. The joke
is the collision with a habit that will not change by 2030 — a
grandmother's care routine. "Have you eaten?" and "get home safe" simply
extend to the newest visitor at the door, and the second clause is the
surprise that turns a cute image into a punchline. Nobody is the butt of
the joke, it reads aloud in one breath, and it sounds like a headline a
reasonable person could imagine reading in 2030. `IDEA.md` records the
eleven candidates that were compared and why this one won.

## Run it

```sh
python3 main.py
```

This writes the line plus a newline to `/output/entry.txt` and prints the
line with its character count. For a local test, point `OUTPUT_PATH`
somewhere writable:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

Before writing, the program validates its own line: non-empty, a single
line, 1–160 characters, and encodable as UTF-8.

## Files

- `main.py` — the entry program; writes the line to `/output/entry.txt`
  (or `$OUTPUT_PATH`) after self-validation.
- `IDEA.md` — candidate lines, elimination notes, and the final choice.
- `README.md` — this file.
- `LICENSE` — MIT license.
- `.makefun/owner.json` — make.fun repository ownership claim.
