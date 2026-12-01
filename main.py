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


def main() -> None:
    emit()


if __name__ == "__main__":
    main()
