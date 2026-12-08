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


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SENTENCE + "\n")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
