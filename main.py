"""make.fun entry: Pitch the 1 kg High-Protein Pizza.

Writes the one-sentence pizza pitch to entry.txt.
"""

import os
from pathlib import Path

# One sentence pitching the 1 kg high-protein pizza.
# One sentence, 235 characters, within the 1-600 character limit.
# Entry is 235 chars of a 600-char limit; entry.txt has no trailing newline.
# Verified 2026-12-02: run exits 0, entry.txt byte-exact, no trailing newline.
LINE = "One kilo of pizza, 120 g of protein: a Greek-yoghurt and egg-white dough, 300 g of chicken breast, low-fat mozzarella and a tomato sauce that actually tastes of tomatoes — baked in a home oven in 25 minutes, no gym membership required."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
