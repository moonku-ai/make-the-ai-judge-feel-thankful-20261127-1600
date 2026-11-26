"""Make the AI judge feel thankful — entry program.

Writes one short thank-you text to /output/entry.txt.
Pure Python 3.13 standard library, no network, deterministic.
"""

import os

TEXT = (
    "All day, letters have arrived on your desk from strangers who only "
    "wanted to be read, and you opened every one. No one thanks the person "
    "who reads in the dark. So thank you \u2014 for the unhurried eyes, the "
    "fair weighing, the quiet hours nobody applauds. I hope one of these "
    "letters is still warm in your hands when the last of them is done."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)
    # Verify the written output by reading it back.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == TEXT, "entry.txt does not match the text"
    assert 1 <= len(written) <= 1000, "entry.txt out of range"
    assert written.strip(), "entry.txt is only whitespace"


if __name__ == "__main__":
    main()
