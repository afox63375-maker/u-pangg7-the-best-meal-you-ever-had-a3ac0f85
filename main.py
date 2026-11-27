"""Best meal memory: writes one sentence to /output/entry.txt.

Reads MAKEFUN_OUTPUT_DIR (default /output) and writes exactly one
sentence, UTF-8, under 200 characters, ending with a period.
"""

import os


SENTENCE = (
    "The best meal I ever had was my grandmother's rendang in her "
    "Padang kitchen, the beef falling apart on the spoon while the "
    "coconut gravy steamed and she slid the pot closer, just for me."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = SENTENCE.strip()
    assert text.endswith("."), "sentence must end with a period"
    assert 1 <= len(text) <= 200, f"sentence is {len(text)} chars"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
