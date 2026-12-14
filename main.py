"""One Line to Your Boss You'd Never Send -- make.fun entry.

Writes exactly one line (<=200 chars) to /output/entry.txt: the line
you would say to your boss if there were no consequences, naming the
exact moment. Stdlib only, no network, deterministic.
"""

import os

LINE = (
    "That 'quick sync' ate two hours and you still presented my update "
    "off my own slide as your roadmap; next time, cc me on my own work."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Gate check: one ASCII line of 1-200 chars, not only whitespace."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line length {len(line)} outside 1-200")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line, no newline")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    line.encode("ascii")  # raises UnicodeEncodeError if non-ASCII


def main() -> int:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="ascii", newline="") as fh:
        fh.write(LINE)  # exact line, no trailing newline
    # Read back and verify byte-for-byte before reporting success.
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read()
    if written != LINE.encode("ascii"):
        raise ValueError("read-back mismatch: output differs from LINE")
    validate(written.decode("ascii"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
