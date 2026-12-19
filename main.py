#!/usr/bin/env python3
"""Smart Fridge Judges: writes the fridge's group-chat line."""
import os

LINE = (
    "Fourth opening at 2 AM, so I posted the photo here: Dan, one sock, "
    "eating shredded cheese straight from the bag like it owed him money."
)


def main() -> None:
    # Gate: one UTF-8 sentence of 1-180 characters.
    assert 1 <= len(LINE) <= 180, len(LINE)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
