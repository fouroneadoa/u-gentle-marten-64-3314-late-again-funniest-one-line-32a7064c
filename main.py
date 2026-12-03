"""Late Again: Funniest One-Line Excuse — make.fun entry.

Writes one line (1-159 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to $OUT_DIR). Stdlib only.
"""

import os
import sys

ENTRY = (
    "Sorry I'm late \u2014 my lift stopped between floors 4 and 5 "
    "with a man eating a full roast dinner, "
    "and I stayed to watch him finish the gravy."
)

MAX_CHARS = 159


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry length {len(text)} outside 1..{MAX_CHARS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        print("neither MAKEFUN_OUTPUT_DIR nor OUT_DIR is set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
