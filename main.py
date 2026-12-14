#!/usr/bin/env python3
"""Write one home recipe line: a dish and the trick that tastes of home.

The trick is mayonnaise on the outside of a grilled cheese, pressed
under Dad's kettle until the crust crackles like thin ice. The payoff
is one bite turning Dad into a restaurant critic at his own table.
"""

import os
from pathlib import Path

LINE = (
    "Grilled cheese, mayo outside, pressed under Dad's kettle "
    "till the crust crackled like thin ice: he took one bite and "
    "asked Mom what restaurant this was."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 200, "the gate allows 1 to 200 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    # One dominant thing, proven in the same breath: the crackle.
    assert line.startswith("Grilled cheese"), "name the dish first"
    assert "mayo outside" in line, "the trick is mayo, not butter"
    assert "pressed under Dad's kettle" in line, "the press is the move"
    assert "crackled like thin ice" in line, "the focal sound"
    assert "what restaurant this was" in line, "Dad's verdict last"
    assert line.endswith("."), "one natural utterance, closed cleanly"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
