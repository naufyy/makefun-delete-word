"""Entry for u-puan-the-word-you-d-delete-from-the-dictionary-9e774bc2.

Writes the single word to erase from the dictionary to /output/entry.txt.
"""

import os

ENTRY = "synergy"  # Proxy-judged winner (5 wins): deleting the corporate buzzword
# itself is the joke — every slide deck loses its favourite filler at once.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
