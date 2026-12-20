from pathlib import Path

LINE = "You turned me to face the wall in June; I've given up asking to be turned back. The wall and I have had six months to discuss you."


def main() -> None:
    output_path = Path("/output") / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(f"{LINE}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
