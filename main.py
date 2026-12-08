"""The Hundred-Play Pitch Jam — make.fun entry.

Writes one four-line game pitch to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default /output): Name, Hook (one sentence on why it is fun),
Core loop (what the player does in the first 30 seconds) and
Why replay (what makes every run different and pulls you back).

Gate: UTF-8 text, 1-800 characters, exactly four lines, at most
120 words.
"""
import os
from pathlib import Path

TEXT = (
    "Name: Salt & Signal\n"
    "Hook: You run the last lighthouse on a coast that moves, guiding "
    "ships home with a lamp you can only aim by listening.\n"
    "Core loop: In the first 30 seconds you swing the lamp toward a "
    "ship's horn, match the colour it flashes, and steer it past the rocks "
    "before the fog takes it.\n"
    "Why replay: Every night the coast reshuffles its 14 coves and hides "
    "a different wreck's cargo, and each ship you save adds its flag to "
    "your tower \u2014 47 flags to collect."
)

MAX_CHARS = 800
MAX_WORDS = 120


def main() -> None:
    lines = TEXT.split("\n")
    if len(lines) != 4:
        raise SystemExit(f"entry must be exactly 4 lines, got {len(lines)}")
    if not (1 <= len(TEXT) <= MAX_CHARS):
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(TEXT)}")
    words = len(TEXT.split())
    if words > MAX_WORDS:
        raise SystemExit(f"entry must be at most {MAX_WORDS} words, got {words}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(target.read_text(encoding="utf-8"))
    print(f"chars: {len(TEXT)}  words: {words}  lines: {len(lines)}")


if __name__ == "__main__":
    main()
