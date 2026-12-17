#!/usr/bin/env python3
"""late-work-line-20261217d — one-line excuse for being late to work.

Standard library only. Fully deterministic: no randomness, no clock reads,
no network. Writes entry.txt (UTF-8, one line plus exactly one trailing
newline) into MAKEFUN_OUTPUT_DIR if set, else /output, creating the
directory when it does not exist, and asserts the finished length against
the coordinator gate before writing.
"""

import os
import pathlib

GATE_CHARS = 160  # coordinator gate: characters including the trailing newline
TARGET_CHARS = (115, 152)  # coordinator target band, including the newline
TARGET_WORDS = (18, 28)  # conservative safety band; no published word cap

ENTRY = (
    "A neighbour's mattress is wedged across our stairwell for bulk pickup; "
    "I lost a five-minute fight with it, and lobby CCTV will show the mattress won."
)


def build() -> str:
    """Return the finished file text: one line, one trailing newline."""
    line = " ".join(ENTRY.split())
    assert "\n" not in line and "\r" not in line, "entry must remain a single line"
    total = len(line) + 1  # the exactly-one trailing newline counts against the gate
    assert total <= GATE_CHARS, f"{total} chars incl newline exceed the {GATE_CHARS}-char gate"
    assert TARGET_CHARS[0] <= total <= TARGET_CHARS[1], (
        f"{total} chars incl newline sit outside the {TARGET_CHARS[0]}-{TARGET_CHARS[1]} band"
    )
    words = line.split(" ")
    assert TARGET_WORDS[0] <= len(words) <= TARGET_WORDS[1], (
        f"{len(words)} words sit outside the {TARGET_WORDS[0]}-{TARGET_WORDS[1]} band"
    )
    return line + "\n"


def main() -> None:
    text = build()
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(text, encoding="utf-8")
    print(f"wrote {path}: {len(text)} chars incl newline, {len(text[:-1].split())} words")


if __name__ == "__main__":
    main()
