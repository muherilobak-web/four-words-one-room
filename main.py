#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes the entry text to entry.txt inside the harness output directory.
Deterministic, no network, no reads outside this repository.
"""

import os

ENTRY = (
    'I thought the video call had ended. '
    '"Finally \u2014 is he always that boring? Oh, you\'re still here."'
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
