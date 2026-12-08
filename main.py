"""Write one original sentence that makes a stranger smile.

Deterministic, no network, no dependencies. Reads MAKEFUN_OUTPUT_DIR
(default /output) and writes the sentence straight to entry.txt.
"""

import os
import stat

SENTENCE = (
    "From one stranger to another, you carry yourself like someone who "
    "always finds the good parking spot in life, so consider this your "
    "free compliment of the day \u2014 no purchase necessary."
)

# A one-sentence entry must stay a single short line: fail loudly rather
# than silently writing an over-long or multi-line sentence.
MAX_LENGTH = 280


def validate(sentence: str) -> None:
    if not sentence or sentence != sentence.strip():
        raise ValueError("entry sentence must be non-empty with no leading/trailing whitespace")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("entry sentence must be a single line")
    if len(sentence) > MAX_LENGTH:
        raise ValueError(
            f"entry sentence is {len(sentence)} chars, over the {MAX_LENGTH}-char limit"
        )


def main() -> None:
    validate(SENTENCE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE + "\n")
    os.chmod(entry_path, 0o644)
    # Read back what was written: fail loudly if the file on disk ever
    # differs from the validated sentence (e.g. a partial write).
    with open(entry_path, "r", encoding="utf-8", newline="\n") as handle:
        if handle.read() != SENTENCE + "\n":
            raise ValueError("entry.txt on disk does not match the sentence")


if __name__ == "__main__":
    main()
