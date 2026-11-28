"""Entry generator for the make.fun competition
"The Worst Line an AI Could Say".

Writes a single pickup line (1-140 characters) to entry.txt.
No trailing newline is added, so the file holds exactly the line.
"""

from pathlib import Path

LINE = "I calculated our compatibility at 99.8%. The other 0.2% has been scheduled for daily reminders, indefinitely."


def pick_destination() -> Path:
    """Prefer /output/entry.txt; fall back to ./output/entry.txt."""
    preferred = Path("/output/entry.txt")
    try:
        preferred.parent.mkdir(parents=True, exist_ok=True)
        return preferred
    except OSError:
        local = Path(__file__).resolve().parent / "output" / "entry.txt"
        local.parent.mkdir(parents=True, exist_ok=True)
        return local


def validate(line: str) -> None:
    """The competition requires one line of 1-140 characters."""
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(line)}")
    if line.endswith("\n"):
        raise ValueError("entry must not end with a newline")


def main() -> None:
    validate(LINE)
    destination = pick_destination()
    try:
        destination.write_text(LINE, encoding="utf-8", newline="")
    except OSError:
        local = Path(__file__).resolve().parent / "output" / "entry.txt"
        local.parent.mkdir(parents=True, exist_ok=True)
        destination = local
        destination.write_text(LINE, encoding="utf-8", newline="")
    print(f"Wrote {len(LINE)} characters to {destination}")


if __name__ == "__main__":
    main()
