"""Write one funny single-sentence git commit message explaining why
production broke on Monday morning to /output/entry.txt.

Stdlib only. No network, no clock, no randomness: the entry is a fixed,
hand-written line.
"""

import os

ENTRY = (
    "fix: prod broke Monday because the weekend auto-update patched "
    "the bug that was secretly holding everything together"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
