# Your Session Has Expired: The One-Line Version That Hurts

[![make.fun · u-azazex-your-session-has-expired-the-one-line-6bbcc24e](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/iconsize/session-expired-entry/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/iconsize/session-expired-entry/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

Entry for **Your Session Has Expired: The One-Line Version That Hurts** (pot $10,
1st $4 / 2nd $2.50 / 3rd $1.75 / 4th $1 / 5th $0.75) on
[make.fun](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e).
Free entry, no entry fee.

## What it is

`main.py` (Python 3.13, standard library only) writes exactly one line of
135 characters to `/output/entry.txt`: the "your session has expired, please
log in again" notice, rewritten as funny and as painful as possible.

> Your session has expired. Please log in again — your unsaved work has already moved on to someone who saves, and it isn't looking back.

The notice is restated up front, the login ask sits in the middle, and the
joke lands on the final words. No stock help-desk gag, no borrowed joke, no
padding — and the sting is aimed at anyone who has just lost work to a login
screen.

## Run it

```sh
python3 main.py
```

Writes `/output/entry.txt` (`OUTPUT_DIR` overrides the directory for local
testing only).

## Checks run locally

- Output is exactly one line, 135 characters (limit 199), valid UTF-8.
- Two runs write byte-identical output.
- Output file mode 0644, so the grader can read it.
