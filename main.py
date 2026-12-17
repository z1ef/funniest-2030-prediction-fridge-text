"""Write one 2030 prediction line into the bounty entry file."""

import os
from pathlib import Path

LINE = "In 2030, the 7:42 self-driving bus will hold its doors for one running man, then bill all 31 passengers $0.03 each for the delay, itemized as 'kindness.'"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
