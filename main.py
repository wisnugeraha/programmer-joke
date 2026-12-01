"""The One-Liner Room: Funniest Programmer Joke — make.fun entry.

Writes the one-line entry to /output/entry.txt, gated to 1..140 chars.
"""

LINE = "I told my wife she was the only exception I'd ever catch — she threw me, and I still haven't handled it."
MAX = 140
OUTPUT = "/output/entry.txt"


def gate() -> None:
    """Exit 1 unless LINE is a non-blank string of 1..MAX characters."""
    if not isinstance(LINE, str) or not LINE.strip() or not 1 <= len(LINE) <= MAX:
        raise SystemExit(1)


def emit() -> None:
    """Write LINE plus a trailing newline to /output/entry.txt."""
    gate()
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def confirm() -> None:
    """Re-read /output/entry.txt and exit 1 unless it matches LINE exactly."""
    with open(OUTPUT, "r", encoding="utf-8") as f:
        content = f.read()
    if content != LINE + "\n":
        raise SystemExit(1)


def report() -> None:
    """Print the entry's character count."""
    print(f"entry: {len(LINE)} chars (max {MAX})")


def main() -> None:
    emit()
    confirm()
    report()


if __name__ == "__main__":
    main()
