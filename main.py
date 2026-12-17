"""The Funniest 2030 Prediction in One Line (make.fun program/v1).

Writes the entry line to /output/entry.txt, the file channel the kit
RULES specify for this bounty. It only writes that one file.
"""

LINE = (
    "In 2030, the 7:42 self-driving bus will hold its doors "
    "for one running man, then bill all 31 passengers $0.03 each "
    "for the delay, itemized as 'kindness.'"
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
