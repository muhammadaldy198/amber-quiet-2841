from pathlib import Path

LINE = "Agents will ship better everyday apps by 2027 because your mother's grocery app will still get patched nightly by whatever replaced the human who launched it and quit."


def main() -> None:
    assert 1 <= len(LINE) <= 180
    assert LINE.strip() and "\n" not in LINE and "\r" not in LINE
    assert LINE.endswith("quit.") and LINE.count(".") == 1
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
