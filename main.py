import os

LINE = (
    "You named me Gerald, watered the plastic fern beside me for a month, "
    "and called my wilting 'dramatic'; it has sent condolences and custody papers."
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
