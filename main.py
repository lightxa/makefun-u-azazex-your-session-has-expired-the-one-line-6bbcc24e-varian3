from pathlib import Path

LINE = (
    "I spent 11 minutes clicking traffic lights to prove I'm human, "
    "then my session expired, so now I get to prove it all over again."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
