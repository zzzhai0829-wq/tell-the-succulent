import os

ENTRY = "It's 3 p.m. and I'm running on fumes and your fingerprints. Coffee, or I tell the succulent everything."

MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
