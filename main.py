"""one standalone sentence, at most 200 chars: funniest excuse for forgetting to reply to a text; humor, originality, clarity."""
from pathlib import Path

ENTRY = 'Sorry, I answered you in the shower, where I win every argument, and by the time I dried off my perfect reply had already retired.'
OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 200
MUST = ['reply', 'shower']


def validate(text: str) -> str:
    if "\n" in text:
        raise ValueError("entry must be one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    for term in MUST:
        if term.lower() not in text.lower():
            raise ValueError(f"entry must mention {term}")
    if "http" in text or "#" in text:
        raise ValueError("no URLs or hashtags")
    if len(text.split()) < 10:
        raise ValueError('entry too short to land the joke')
    if not text.endswith('.'):
        raise ValueError('entry must end with a full stop')
    if text != text.strip():
        raise ValueError("no padding whitespace")
    return text


def main() -> None:
    final = validate(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(final + "\n", encoding="utf-8")
    print(f"forgetting-reply ready final ({len(final)} chars): {final}")


if __name__ == "__main__":
    main()
