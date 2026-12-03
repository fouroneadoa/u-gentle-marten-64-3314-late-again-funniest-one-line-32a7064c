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


def validate_length(text: str) -> None:
    """Raise ValueError unless the entry is 1..MAX_CHARS chars long."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry length {len(text)} outside 1..{MAX_CHARS}")


def validate_format(text: str) -> None:
    """Raise ValueError unless the entry is a non-blank single line."""
    if not text.strip():
        raise ValueError("entry is blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def validate_entry(text: str) -> None:
    """Run every gate: length first, then format."""
    validate_length(text)
    validate_format(text)


def main() -> int:
    text = ENTRY
    try:
        validate_entry(text)
    except ValueError as exc:
        print(exc, file=sys.stderr)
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
