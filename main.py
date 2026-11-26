"""Draft flaw: the first line lacked the checkout's judgement. Revision fix: specify twelve yoghurts, no spoon, and call out the missing plan."""

import os
from pathlib import Path

TEXT = "Twelve yoghurts, no spoon, no plan: bold of you to call this a grocery strategy."

def main() -> None:
    text = TEXT.strip()
    assert text == TEXT
    assert "\n" not in text and "\r" not in text
    assert 1 <= len(text) <= 200
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")

if __name__ == "__main__":
    main()
