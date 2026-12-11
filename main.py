"""BTC Tomorrow: The Sharpest One-Line Call — writes the one-line BTC closing-price call to /output/entry.txt."""

import os

SENTENCE = "BTC closes at $46,500 tomorrow — every bounce dies under $47,900 as trapped $51,100 buyers keep selling into thin weekend bids."


def validate(text):
    if not isinstance(text, str):
        raise ValueError("entry must be a str")
    if not (1 <= len(text) <= 160):
        raise ValueError("entry must be 1-160 chars")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must not contain newline characters")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    for ch in text:
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError("entry must not contain control characters")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not text.endswith((".", "!", "?")):
        raise ValueError("entry must end with . ! or ?")
    text.encode("utf-8")
    if not text.startswith("BTC closes at $"):
        raise ValueError("entry must start with 'BTC closes at $'")
    if "tomorrow" not in text:
        raise ValueError("entry must contain 'tomorrow'")
    if "$46,500" not in text:
        raise ValueError("entry must carry the $46,500 target")
    return True


def main():
    validate(SENTENCE)
    out_path = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
