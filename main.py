"""Toddler's One-Line Negotiation entry.

Writes one line (at most 120 characters) to /output/entry.txt.
"""

import os

LINE = (
    "Nooo, ten more minutes. My nightlight is scared of the dark, "
    "I gotta watch it till it sleeps first, then me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
