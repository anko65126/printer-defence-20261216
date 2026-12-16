import os

LINE = (
    "I printed 3 copies because you pressed print 3 times, then I jammed on "
    "page 2 of the 40-page report you sent at 4:58. I am not broken. I am "
    "the only one here who keeps records."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
