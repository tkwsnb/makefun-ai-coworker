from pathlib import Path

SETUP = "My AI coworker finishes in 4 seconds"
PUNCHLINE = "then I spend an hour explaining to our boss why its confident answer was fiction."
OUTPUT_PATH = Path("/output/entry.txt")


def build_entry() -> str:
    return ", ".join((SETUP, PUNCHLINE))


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(build_entry().encode("utf-8"))


if __name__ == "__main__":
    main()
