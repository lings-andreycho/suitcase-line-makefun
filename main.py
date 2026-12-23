"""One line from your suitcase after the trip.

Writes a single first-person line, spoken by the suitcase itself,
to /output/entry.txt (or ./entry.txt when /output does not exist).
"""

from pathlib import Path

LINE = (
    "Three chargers, zero clean underwear, a snow globe I never asked "
    "to carry, one night on the airport floor — then a week zipped by your door."
)


def validate(line: str) -> None:
    """Guard the brief: 1-160 characters, exactly one clean line."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(line)}")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if any(char in line for char in "\r\n"):
        raise ValueError("line must be a single line")


def main() -> None:
    validate(LINE)

    output_dir = Path("/output")
    target = output_dir / "entry.txt" if output_dir.is_dir() else Path("entry.txt")
    target.write_text(LINE + "\n", encoding="utf-8")

    written = target.read_text(encoding="utf-8")
    if written != LINE + "\n":
        raise RuntimeError(f"unexpected content written to {target}")
    print(LINE)


if __name__ == "__main__":
    main()
