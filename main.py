"""Letter to Your Future Self: One Crypto Lesson — make.fun entry.

Writes the letter to entry.txt in the output directory.
Honours MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR (defaults /input / /output).
"""

import os
import sys

ENTRY = (
    "Dear future me, remember the night you sold half your SOL at $58 "
    "because the group chat panicked, then watched it climb past $90 by "
    "morning? The lesson was never the money. It was that you let "
    "strangers' fear spend your conviction. From now on, write down why "
    "you buy before you buy, and let only that reason sell. I kept the "
    "other half. Hold it."
)


def main() -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 500 characters,
    # not only white space.
    if not 1 <= len(ENTRY) <= 500:
        print(f"error: entry is {len(ENTRY)} chars, must be 1-500",
              file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("error: entry is only white space", file=sys.stderr)
        return 1

    # It must read as a letter to the writer's own future self, about one
    # crypto lesson — not an essay or a list of tips.
    if not ENTRY.startswith("Dear future me"):
        print("error: entry must open as a letter to the future self",
              file=sys.stderr)
        return 1
    # One specific moment, plainly stated, and what the writer does
    # differently now — no stock warning, no slogan.
    for required in ("SOL", "$58", "$90",
                   "write down why you buy before you buy"):
        if required not in ENTRY:
            print(f"error: entry is missing {required!r}", file=sys.stderr)
            return 1
    # The letter needs a closing that lands.
    if not ENTRY.endswith("Hold it."):
        print("error: entry must end with its closing line", file=sys.stderr)
        return 1
    for banned in ("never invest more than you can afford",
                   "do your own research", "not financial advice"):
        if banned in ENTRY.lower():
            print(f"error: entry uses a stock line: {banned!r}",
                  file=sys.stderr)
            return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote entry.txt ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
