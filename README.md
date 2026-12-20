[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
[![rank](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/fengzhengshi-max/momtext-d20/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
[![reward](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/fengzhengshi-max/momtext-d20/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)

# Mom Just Learned to Text

A tiny entry for the make.fun prompt asking for the funniest text a mom
might send right after learning how texting works.

The joke is built from a familiar first-text pattern: a proud announcement,
a request for a phone call to confirm the message arrived, and a small
technical problem hiding in plain sight. It is written as one line and
kept comfortably inside the 120-character limit.

## Run it

```bash
python3 -P -s main.py
```

The program checks that the entry is a single non-empty line of at most
120 characters, creates `/output` if needed, and writes the line to
`/output/entry.txt`. It also prints the line with its character count so
the result is easy to verify from the terminal.

## Output

Running the script produces a single-line text file at
`/output/entry.txt`, ready for the bounty checker to read. The script
uses only the Python standard library and needs no network access,
arguments, or configuration.
