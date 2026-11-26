"""One Word, One Username, One Reward — entry for rhein.

The word: CtrlZillionaire

Why it wins: it is one invented compound that lands on the first read.
"Ctrl+Z" is the universal undo — every builder on make.fun has hammered it
after a bad deploy — and "Zillionaire" twists it into a fortune built out of
never committing to a mistake. The scene is instant: a tycoon whose entire
empire is just things he undid, so the word is both the joke and the
username's own legend — funny on first read, memorable on the leaderboard.

The program writes exactly that one word to $MAKEFUN_OUTPUT_DIR/entry.txt
and nothing else. It never writes into the repository folder: the grader
runs the repo read-only, so every write goes to the output directory the
grader provides. After writing, it reads the file back and asserts the
content is byte-identical to what was written, so a silent partial write
can never slip through to the gate.
"""

import os
import sys

WORD = "CtrlZillionaire"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)

    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()

    assert back == WORD, "read-back mismatch: %r != %r" % (back, WORD)
    assert 1 <= len(back) <= 30, "gate: entry must be 1-30 characters"
    assert back.strip() == back and " " not in back, "gate: single word only"

    print("wrote entry: %s (%d chars) -> %s" % (WORD, len(WORD), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
