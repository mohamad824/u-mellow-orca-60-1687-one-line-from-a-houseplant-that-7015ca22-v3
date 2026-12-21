"""Houseplant that has given up: the succulent got watered."""

import os

CONFESSION = (
    "Tell the succulent I said nothing. We both know who got watered "
    "while you were on vacation, and it was not the one with feelings."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as pot:
        pot.write(CONFESSION + "\n")


if __name__ == "__main__":
    main()
