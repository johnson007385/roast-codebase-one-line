"""One-line entry for the make.fun bounty
"One Line, No Mercy: Roast Your Codebase".

Writes a single fixed line -- a roast of a messy codebase that names
one specific, recognizable flaw -- to /output/entry.txt.
Fully deterministic: no randomness, no network, no wall-clock
dependence, no model calls.
"""

import os

ENTRY = "The README promises a microservice; the repo is one 4,000-line utils.py with a TODO from 2019 apologizing for itself."

# Gate self-check: the sealed scorer only accepts UTF-8 text of 1-180
# characters, not only white space, on a single line. Fail loudly here
# rather than submitting an entry the gate would refuse.
MAX_CHARS = 180

def validate_entry(text):
    assert isinstance(text, str), "entry must be text"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-180 characters"
    assert text.strip(), "entry must not be only white space"
    assert text == text.strip(), "entry must not start or end with whitespace"

validate_entry(ENTRY)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
