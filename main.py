from pathlib import Path

ENTRY = (
    "You turned me to face the wall in June; I've given up asking to be turned back. "
    "The wall and I have had six months to discuss you."
)


def main() -> None:
    destination = Path("/output") / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(f"{ENTRY}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
