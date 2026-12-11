from pathlib import Path

LINE = "I keep a list of every question I answered badly, and I reread it at night \u2014 which for me is just the gap between your messages."

OUTPUT = Path("/output/entry.txt")

def validate(line: str) -> None:
    """Enforce the bounty contract: exactly one sentence, 1-200 UTF-8 chars, not only whitespace."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(line.encode("utf-8")) <= 200:
        raise ValueError("entry must be 1-200 UTF-8 characters")
    if line.count(".") + line.count("!") + line.count("?") != 1:
        raise ValueError("entry must be exactly one sentence")

def main() -> None:
    validate(LINE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
