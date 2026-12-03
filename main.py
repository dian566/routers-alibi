#!/usr/bin/env python3
"""The Router's Alibi — one funny line, in the voice of a WiFi router
explaining why it dropped the connection at the worst possible moment.

Writes the entry to /output/entry.txt (1-140 characters, UTF-8).
"""

ENTRY = "Sorry \u2014 I saw the words 'final round' and panicked. One job, one bar of signal, and I chose violence at the worst second."

# The gate only accepts 1-140 characters of non-whitespace UTF-8 text.
assert ENTRY.strip(), "entry must not be only whitespace"
assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, must be 1-140"


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)}-char entry to /output/entry.txt")


if __name__ == "__main__":
    main()
