"""One home recipe line: a dish and the trick that makes it taste like home."""

import os
from pathlib import Path

LINE = (
    "Grandma's chicken soup: simmer till the stairwell smells like Sunday, "
    "salt it last, and taste it standing up from the ladle - sitting down "
    "is where the home taste leaks out."
)


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
