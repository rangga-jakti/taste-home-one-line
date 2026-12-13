#!/usr/bin/env python3
"""Write one home recipe line: a dish and the trick that tastes of home.

The trick is mayonnaise on the outside of a grilled cheese, pressed
under the kettle in cast iron until the crust shatters. The humour is
Dad calling the result extra crispy and meaning it as praise.
"""

import os
from pathlib import Path

LINE = (
    "Grilled cheese, mayo outside, cast iron, pressed under the kettle "
    "till it shatters and pulls in strings: Dad called that extra "
    "crispy, and meant it as praise."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 200, "the gate allows 1 to 200 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    # The dish, the one trick, and the family detail all have to land.
    assert line.startswith("Grilled cheese"), "name the dish first"
    assert "mayo outside" in line, "the trick is mayo, not butter"
    assert "pressed under the kettle" in line, "the press is the move"
    assert "shatters and pulls in strings" in line, "crust and cheese pull"
    assert "extra crispy" in line and "praise" in line, "Dad's compliment"
    assert line.endswith("."), "one natural utterance, closed cleanly"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
