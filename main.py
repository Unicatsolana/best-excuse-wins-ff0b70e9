"""Best Excuse Wins entry: writes one excuse line to /output/entry.txt."""

import os
from pathlib import Path

ENTRY_TEXT = (
    "My toddler found the send button before I found the attachment, "
    "so legal has the draft and you have this apology."
)


def check_gate(text: str) -> None:
    """Fail loudly rather than ship a line the gate would reject."""
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, gate is 1-140"
    assert text.strip(), "entry is only white space"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert text.endswith("."), "entry must be a single finished sentence"
    assert text.count(".") == 1, "entry must be a single sentence"


def main() -> None:
    check_gate(ENTRY_TEXT)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
