"""One Line: The Funniest Excuse for Being Late — make.fun mini entry."""

from pathlib import Path

LINE = (
    "Sorry I'm late — a goose took the crosswalk, made eye contact, "
    "and I knew one of us wasn't leaving with dignity."
)
MAX_CHARS = 200
OUTPUT_PATH = Path("/output/entry.txt")


def validate(text: str) -> None:
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"line must be 1..{MAX_CHARS} chars, got {len(text)}")
    if text != text.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")


def main() -> None:
    validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    written = OUTPUT_PATH.read_bytes()
    if written != LINE.encode("utf-8"):
        raise ValueError("read-back mismatch: /output/entry.txt != LINE bytes")
    print(LINE)


if __name__ == "__main__":
    main()
