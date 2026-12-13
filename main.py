"""Write one exact Bitcoin price call for Friday, Dec 18, 2026 to /output/entry.txt."""
import os
import sys

LINE = "BTC $46,650 Friday, Dec 18: with $197.2M leaving spot ETFs Dec 11, no bid is left to absorb selling from Japan's expected 1.50% hike that morning."


def guard(line: str) -> str:
    """Enforce the sealed gate: UTF-8 text, 1-160 characters, one line, not only whitespace."""
    if not line or not line.strip():
        raise ValueError("entry line is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must stay a single line: newline characters are not allowed")
    if len(line) > 160:
        raise ValueError(f"entry line is {len(line)} characters, over the 160-character gate")
    line.encode("utf-8")  # raises if not encodable as UTF-8
    return line


def main() -> int:
    text = guard(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
