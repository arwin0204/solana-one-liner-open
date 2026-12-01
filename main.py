"""The Solana One-Liner Open — entry program.

Writes a single one-line pitch for the Solana network to
/output/entry.txt. The line is fixed, deterministic, and needs no
network access: it pitches what the network itself does (moving money
fast and almost free) to someone who has never used it, with no coin,
price, or promised return in it.
"""

import os

ENTRY = (
    "Solana moves money around the world in under a second for less "
    "than a penny \u2014 waiting for a payment suddenly feels old-fashioned."
)


def main() -> None:
    # The gate counts every character in entry.txt (1-200, UTF-8, not
    # only whitespace), so the file holds exactly the line: no trailing
    # newline, no leading/trailing spaces.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} characters, must be 1-200"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text == ENTRY, "entry must be emitted exactly as written"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
