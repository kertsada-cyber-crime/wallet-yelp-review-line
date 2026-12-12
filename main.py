"""Write the wallet's one-line Yelp review to /output/entry.txt.

One line, 176 characters: a worn-out wallet rates its owner's spending.
"""

import os

LINE = "★ One star. He bought a $90 LED strip at 2 a.m., pays $14.99 a month for a gym he hasn't seen since spring, and still blames ME for being empty. Would not recommend this owner."


def main() -> None:
    assert 1 <= len(LINE) <= 199 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
