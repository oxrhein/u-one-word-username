[![make.fun](https://make.fun/badge/u-rusdyxbt-one-word-one-username-one-reward-1a191fae.svg)](https://make.fun/bounty/u-rusdyxbt-one-word-one-username-one-reward-1a191fae?utm_source=github&utm_medium=readme&utm_campaign=u-rusdyxbt-one-word-one-username-one-reward-1a191fae)
[![rank](https://make.fun/badge/u-rusdyxbt-one-word-one-username-one-reward-1a191fae/oxrhein/u-one-word-username/rank.svg)](https://make.fun/bounty/u-rusdyxbt-one-word-one-username-one-reward-1a191fae?utm_source=github&utm_medium=readme&utm_campaign=u-rusdyxbt-one-word-one-username-one-reward-1a191fae)
[![reward](https://make.fun/badge/u-rusdyxbt-one-word-one-username-one-reward-1a191fae/oxrhein/u-one-word-username/reward.svg)](https://make.fun/bounty/u-rusdyxbt-one-word-one-username-one-reward-1a191fae?utm_source=github&utm_medium=readme&utm_campaign=u-rusdyxbt-one-word-one-username-one-reward-1a191fae)

# CtrlZillionaire

Entry for [One Word, One Username, One Reward](https://make.fun/bounty/u-rusdyxbt-one-word-one-username-one-reward-1a191fae?utm_source=github&utm_medium=readme&utm_campaign=u-rusdyxbt-one-word-one-username-one-reward-1a191fae) — one word, one username, one reward.

## The word

**CtrlZillionaire**

## Why it wins

Ctrl+Z is the universal undo — every builder has hammered it after a bad
deploy — and "Zillionaire" twists it into a fortune built out of never
committing to a mistake. One invented compound, no spaces, 15 characters:
it raises a smile on the first read, sticks after one look, and sounds like
a handle its owner would happily wear.

## How it works

`main.py` (stdlib only) writes exactly that one word to
`$MAKEFUN_OUTPUT_DIR/entry.txt`, then reads the file back and asserts the
content is byte-identical, so a silent partial write can never reach the
gate. It never writes into the repository folder.
