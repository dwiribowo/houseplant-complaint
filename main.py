import os

LINE = (
    "You named me Gerald, then lovingly watered the plastic plant beside me "
    "for a month while I wilted in plain sight; it has since sent condolences."
)


def main():
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
