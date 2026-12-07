"""One Line, One Excuse entry: a game studio's excuse for delaying its game.

The program writes a single sentence (at most 200 characters) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Standard library only, no network, deterministic.
"""

import os
from pathlib import Path

LINE = "We delayed the game because our playtesters kept finishing it, and a game you can finish in a weekend is a game we can only sell once."


def main():
    # One sentence, funny and believable: the excuse itself is the entry.
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
