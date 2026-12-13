import os
from pathlib import Path

LINE = "Fourth night running, I light you eating your sister's birthday cake by hand, mumbling 'tidying the edge.' At breakfast you'll blame Dad. He labelled it twice."


def main() -> None:
    output = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = Path(output) if output.endswith(".txt") else Path(output) / "entry.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
