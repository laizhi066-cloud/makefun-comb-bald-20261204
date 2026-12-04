"""One-line comb sales entry: writes the line to /output/entry.txt."""

import os

TEXT = "Only $5 — the last comb you'll ever need, because unlike your hair, it will never leave you."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
