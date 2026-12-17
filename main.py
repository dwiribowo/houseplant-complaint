"""Houseplant complaint entry: one line, printed and saved."""

import os

COMPLAINT = (
    "You named me Gerald, watered the plastic fern beside me for a month, "
    "and called my wilting 'dramatic'; it has sent condolences and custody papers."
)

OUTPUT_PATH = "/output/entry.txt"


def save(text):
    folder = os.path.dirname(OUTPUT_PATH)
    os.makedirs(folder, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    assert 1 <= len(COMPLAINT) <= 160, "complaint must fit the gate"
    print(COMPLAINT)
    try:
        save(COMPLAINT)
    except OSError:
        pass


if __name__ == "__main__":
    main()
