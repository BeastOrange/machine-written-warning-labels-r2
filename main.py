"""Write a single-line machine-written warning label entry to /output/entry.txt."""

from pathlib import Path

def entry_line() -> str:
    """Return the single warning-label entry line without a trailing newline."""
    return (
        'WARNING: You have pressed "remind me later" 47 times; '
        "this device has stopped reminding you and started warning others about you."
    )


def validate_entry(entry: str) -> None:
    """Validate that the entry line is 1-200 characters and not only whitespace."""
    line = entry.rstrip("\r\n")
    if not line.strip():
        raise ValueError("Entry line must not be empty or whitespace-only.")
    if not (1 <= len(line) <= 200):
        raise ValueError(
            f"Entry line must be between 1 and 200 characters long (got {len(line)})."
        )


def write_entry(target: Path, line: str) -> None:
    """Create parent directory if needed and write the entry line with a trailing newline."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(f"{line}\n", encoding="utf-8")


def main() -> None:
    """Build, validate, and write the entry line to /output/entry.txt, with cwd fallback."""
    line = entry_line()
    validate_entry(line)
    primary = Path("/output/entry.txt")
    fallback = Path("output/entry.txt")
    try:
        write_entry(primary, line)
    except OSError:
        write_entry(fallback, line)


if __name__ == "__main__":
    main()
