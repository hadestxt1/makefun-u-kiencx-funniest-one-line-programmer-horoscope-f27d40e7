"""One-line programmer horoscope entry.

Writes a single forecast line to /output/entry.txt. The line keeps a
straight horoscope voice for most of its length, then turns at the end:
praise for a tidy diff, followed by the one review question nobody
wants to hear about the login page.
"""

from pathlib import Path

SIGN = "Pisces"
OPENING = "A lucky alignment brings praise for your tidy diff this week"
TURN = "right before someone asks why it also deletes the login page"

MAX_CHARS = 159
OUTPUT_PATH = Path("/output/entry.txt")


def horoscope_line() -> str:
    """Assemble the forecast from its opening promise and its turn."""
    return f"{SIGN}: {OPENING}, {TURN}."


def check_line(line: str) -> None:
    """Hold the line to the gate: one line, 1..159 chars, not blank."""
    if not line.strip():
        raise ValueError("horoscope line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("horoscope must stay on one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"horoscope is {len(line)} chars, over {MAX_CHARS}")


def main() -> None:
    line = horoscope_line()
    check_line(line)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
