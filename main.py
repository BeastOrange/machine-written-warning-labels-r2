"""Write a single-line machine-written warning label entry to /output/entry.txt."""

from pathlib import Path

ENTRY_LINE = (
    'WARNING: You have pressed "remind me later" 47 times; '
    "this device has stopped reminding you and started warning others about you.\n"
)


def write_entry(target: Path) -> None:
    """Create parent directory if needed and write the entry line as UTF-8."""
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY_LINE, encoding="utf-8")


def main() -> None:
    """Write the entry line to /output/entry.txt, falling back to output/entry.txt."""
    primary = Path("/output/entry.txt")
    fallback = Path("output/entry.txt")
    try:
        write_entry(primary)
    except OSError:
        write_entry(fallback)


if __name__ == "__main__":
    main()
