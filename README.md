![make.fun](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce.svg)
![rank](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/afox63375-maker/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/rank.svg)
![reward](https://make.fun/badge/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/afox63375-maker/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce/reward.svg)

# Colin, Waiting for Fog

An entry for the make.fun bounty [Santa's Backup Reindeer: The One-Line Naming Contest](https://make.fun/bounty/u-jefflie-santa-s-backup-reindeer-the-one-line-naming-ec9b84ce).

The program is a small, deterministic Python script (standard library only, no network) that writes a single line naming Santa's backup reindeer to `entry.txt`:

> Meet Colin: Rudolph's understudy, still waiting for fog with his name on it.

## Running it

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```

The output directory is taken from the `MAKEFUN_OUTPUT_DIR` environment variable when set, and defaults to `/output`. The line is written as UTF-8 to `entry.txt` inside that directory, followed by a newline. Before writing, the script validates that the line is non-blank, a single line, and between 1 and 160 characters, per the bounty rules on make.fun.
