"""Write the one-line Taste of Home entry to /output/entry.txt.

The trick is the coffee mug smash: boiled potatoes are pressed flat
with the bottom of a coffee mug, which gives every piece a wide,
thin, uneven edge that roasts up crisp in garlic butter. The payoff
is Grandpa, who could not wait for the sheet pan to cool and burned
his fingers stealing the crispy ones straight off it.
"""

import os
from pathlib import Path

ENTRY = (
    "Boiled potatoes smashed flat with a coffee mug and roasted in "
    "garlic butter till the edges crackle and steam smells like "
    "toast: Grandpa burned his fingers stealing the crispy ones "
    "off the sheet pan."
)


def validate(entry: str) -> None:
    """Check the entry against the brief before writing it."""
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    if len(entry) != 198:
        raise ValueError(f"entry must be exactly 198 characters, got {len(entry)}")
    if "\u2014" in entry:
        raise ValueError("entry must not contain an em dash")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    required = (
        "coffee mug",
        "garlic butter",
        "crackle",
        "steam smells like toast",
        "Grandpa burned his fingers",
    )
    for phrase in required:
        if phrase not in entry:
            raise ValueError(f"entry is missing required phrase: {phrase!r}")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
