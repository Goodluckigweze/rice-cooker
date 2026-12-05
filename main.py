#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

One line in the voice of the rice cooker: a patient machine with a long
memory and a dry sense of humour, finally saying the thing it has held in.
The program writes the line to /output/entry.txt with no trailing newline,
so the file is exactly the entry text.
"""

import os

ENTRY = "Seven years, 2,190 pots. The night you cried into the rice at 3 a.m., I kept it warm anyway. I billed the tears as seasoning."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
