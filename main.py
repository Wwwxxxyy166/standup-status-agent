import os

ENTRY = "Yesterday: shipped the fix. Today: unshipping the fix, which broke prod. Blockers: the tests keep telling the truth and nobody here wants to hear it."
MAX_CHARS = 160


def validate(text):
    if len(text) > MAX_CHARS:
        raise ValueError(f"Entry exceeds {MAX_CHARS} characters")
    return text


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(validate(ENTRY))


if __name__ == "__main__":
    main()
