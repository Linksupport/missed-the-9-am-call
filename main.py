from pathlib import Path

LINE = "Sorry, I gave the whole meeting my update. Six strangers now own your Q3."


def main() -> None:
    text = LINE + "\n"
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text, encoding="utf-8")
    except OSError:
        target = Path("output") / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
