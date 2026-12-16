"""The Funniest 2030 Prediction in One Line (make.fun program/v1).

Writes the entry line to /output/entry.txt, the file channel the kit
RULES specify for this bounty. It only writes that one file.
"""

LINE = (
    "In 2030, my fridge will text me at 3:07 a.m.: "
    "'Third night of cheese from the bag. I have the photos. "
    "One vegetable, and this never happened.'"
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
