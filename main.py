"""Write the one-line ramen recipe entry, with no trailing newline."""

import os
from pathlib import Path

ENTRY = (
    "Fry 2 tbsp white miso in butter with ginger and garlic until mahogany caramel, "
    "whisk in hot chicken broth, add wavy noodles boiled 3 minutes, and top with "
    "sweet corn, minced pork, and scallions."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    base = Path(out_dir) if out_dir else Path(__file__).resolve().parent
    base.mkdir(parents=True, exist_ok=True)
    (base / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
