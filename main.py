import os

ENTRY = "Scroll up. You're all agreeing, just in increasingly angry fonts."


def validate(text):
    # Kit gate: /output/entry.txt is UTF-8 text of 1 to 280 characters,
    # not only white space. The task asks for 25 words or fewer.
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if len(text.split()) > 25:
        raise ValueError(f"entry must be 25 words or fewer, got {len(text.split())}")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be blank or padded")
    text.encode("utf-8")
    return text


def main():
    validate(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(path)
    print(ENTRY)
    print(len(ENTRY), "characters,", len(ENTRY.split()), "words")


if __name__ == "__main__":
    main()
