"""One Word for Monday — writes the replacement name for Monday.

The entry is a single word, chosen to read as a real calendar name:
brisk, easy to say, memorable after one hearing, and at home in any
sentence where "Monday" would go. Aurora is the dawn — the first
light of the working week.
"""

import os


def main() -> None:
    word = "Aurora"
    # The gate: one word, 1-20 UTF-8 characters, no spaces, no whitespace.
    if not word or len(word) > 20 or any(ch.isspace() for ch in word):
        raise ValueError("entry must be a single word of 1-20 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(word)


if __name__ == "__main__":
    main()
