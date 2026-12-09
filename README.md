# The Funniest Thing Your Phone Would Say

[![make.fun](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/samidyt/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef-makefun/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef/samidyt/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef-makefun/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef)

Entry for the [make.fun bounty](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef): a program that writes one line — the funniest thing a phone would say if it could talk, in the phone's own voice — to `/output/entry.txt`.

## The line

> Four years in your pocket and I still can't guess your passcode. But I know your ex's birthday by heart.

One joke idea: the phone knows all your secrets except the one thing it is supposed to know. The setup says it can't guess the passcode; the turn lands on the ex's birthday — "by heart" playing on a phone's memory. Phone voice throughout: pocket life, passcode, storage.

## Run

```sh
python3 main.py
```

Writes the line (104 characters, one line, UTF-8) to `/output/entry.txt`. No dependencies, no network, no randomness — the same line every run. A path may be passed as an argument for local testing (`python3 main.py /tmp/entry.txt`).
