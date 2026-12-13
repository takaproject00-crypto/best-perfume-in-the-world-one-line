#!/usr/bin/env python3
"""One Line for the Best Perfume in the World.

Reads the chosen line from prediction.txt, verifies it is a single line
of at most 100 characters, and writes it to /output/entry.txt.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PREDICTION = HERE / "prediction.txt"
OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 100


def main() -> int:
    try:
        raw = PREDICTION.read_text(encoding="utf-8")
    except FileNotFoundError:
        print("prediction.txt not found", file=sys.stderr)
        return 1
    except UnicodeDecodeError:
        print("prediction.txt is not valid UTF-8", file=sys.stderr)
        return 1
    text = raw.replace("\r\n", "\n").replace("\r", "\n").strip()
    if not text:
        print("prediction is empty", file=sys.stderr)
        return 1
    if "\n" in text:
        print("prediction must be a single line", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"prediction is {len(text)} chars, over the {MAX_CHARS} limit", file=sys.stderr)
        return 1
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text + "\n", encoding="utf-8")
    # Round-trip check: what was written must read back as the same line.
    written = OUTPUT.read_text(encoding="utf-8").strip()
    if written != text:
        print("round-trip check failed: written entry differs", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to {OUTPUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
