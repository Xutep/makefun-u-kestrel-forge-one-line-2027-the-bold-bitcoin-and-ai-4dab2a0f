"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in
2027 to /output/entry.txt (program/v1 harness).

The line names Bitcoin, AI and 2027 together, commits to two concrete,
falsifiable claims a reader in 2027 can check: a price threshold with a
date, and a named first — an AI agent closing its first million-dollar
deal paid entirely in Bitcoin.
"""

import os

PREDICTION = (
    "By June 2027, Bitcoin passes $200,000 and an AI agent closes "
    "its first million-dollar deal paid entirely in Bitcoin."
)


def main() -> None:
    text = PREDICTION.strip()
    assert 1 <= len(text) <= 180, f"entry must be 1-180 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    # The brief requires the line to name Bitcoin, AI and 2027 together.
    for term in ("Bitcoin", "AI", "2027"):
        assert term in text, f"entry must name {term}"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
