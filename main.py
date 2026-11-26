"""The Moon Finally Answers Back: a make.fun entry.

Writes the Moon's one-line comeback to /output/entry.txt.
"""
import os

LINE = (
    "Every night: wishes, howls, 3 a.m. vows to change by Monday. "
    "I drift 3.8 cm farther from you each year. Take the hint."
)


def check(text):
    """Mirror the sealed gate: UTF-8, 1 to 240 characters, not only white space."""
    if not text.strip():
        raise SystemExit("entry is blank")
    if not 1 <= len(text) <= 240:
        raise SystemExit(f"entry is {len(text)} characters, must be 1-240")
    text.encode("utf-8")
    return text


def main():
    check(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
