"""One-sentence system-prompt fix for AI coding agents (make.fun).

Writes the final line (one sentence, 1-200 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when the variable
is unset). Standard library only.
"""

import os
from pathlib import Path

LINE = (
    "Never call a fix done until the failing test passes in a fresh "
    "run and git diff shows no file you did not mean to change."
)


def main() -> None:
    # Self-check against the competition gate: one sentence, 1-200 chars.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"Line is {len(LINE)} characters; must be 1-200.")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("Line must be exactly one sentence.")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote {entry_path} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
