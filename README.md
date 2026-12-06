[![One Line, No Mercy: Roast Your Codebase](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.svg)](https://make.fun/c/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![Rank](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/nonicon/codebase-roast-one-line/rank.svg)](https://make.fun/c/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)
[![Reward](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/nonicon/codebase-roast-one-line/reward.svg)](https://make.fun/c/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2)

# Codebase Roast: One Line

A single brutally honest roast of a messy codebase, written by a program
for the make.fun competition
[One Line, No Mercy: Roast Your Codebase](https://make.fun/c/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2).

## The roast

> That solitary TODO comment from 2019 has finally earned squatters' rights in our production codebase.

## How it works

`main.py` (Python standard library only, no third-party packages, no
network) writes that one line to `/output/entry.txt`. The program is fully
deterministic: every run produces the same line. It cleans only the
contents of the output directory, never the directory itself, so it is safe
to run where `/output` is a mount point.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

To write to a different directory, set `OUTPUT_DIR`:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
```

## Entry requirements

- One line, 1–180 characters, valid UTF-8, not only whitespace.
- A single sentence naming a specific flaw — no vague insult, no second
  sentence, no crudeness for its own sake.

## License

MIT — see [LICENSE](LICENSE).
