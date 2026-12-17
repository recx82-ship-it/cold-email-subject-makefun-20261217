"""The Cold Email Subject Line Formula — make.fun entry.

Writes one reusable fill-in subject-line formula plus one filled
example, under 40 words in total and at most 280 characters,
to /output/entry.txt. The example follows the formula exactly:
a named recipient, a specific trigger noticed about their company,
proof from a similar company with a measurable result, and a
low-friction two-minute ask.
"""

from pathlib import Path

LINE = (
    "Formula: [Name], noticed [specific trigger] — we helped "
    "[similar company] [measurable result]. Open to the 2-minute version? "
    "Example: Maya, noticed Brightpath hired 12 reps — we helped "
    "Loopwork cut ramp time 31%. Open to the 2-minute version?"
)

MAX_CHARS = 280
MAX_WORDS_EXCLUSIVE = 40  # brief says "under 40 words in total"


def validate(line: str) -> None:
    """Enforce the brief: formula + example, within word/char limits."""
    assert line.strip() == line and line, "entry must be one trimmed line"
    assert "\n" not in line, "entry must stay a single line"
    assert line.startswith("Formula: "), "entry must lead with the formula"
    assert " Example: " in line, "entry must include a filled example"
    formula, _, example = line.partition(" Example: ")
    assert "[" in formula and "]" in formula, "formula needs placeholders"
    assert "[" not in example, "example must be fully filled in"
    assert len(line) <= MAX_CHARS, f"{len(line)} chars > {MAX_CHARS}"
    words = len(line.split())
    assert words < MAX_WORDS_EXCLUSIVE, f"{words} words, must be < 40"


def write_entry(line: str) -> Path:
    """Write to /output when available, else a local output/ dir.

    Tries each candidate in turn and re-raises the last error if
    neither location is writable, so a silent no-write is impossible.
    """
    last_error: OSError | None = None
    for out in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(line + "\n", encoding="utf-8")
            return out
        except OSError as exc:
            last_error = exc
    raise last_error  # type: ignore[misc]


def main() -> None:
    validate(LINE)
    write_entry(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
