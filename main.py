"""Write one funny single-sentence git commit message explaining why
production broke on Monday morning to /output/entry.txt.

Stdlib only. No network, no clock, no randomness: the entry is a fixed,
hand-written line.
"""

import os

# The line is built from its two beats: the setup (what broke) and the
# punchline (the load-bearing bug). Keeping them separate makes the joke's
# turn visible in the code instead of hiding it in one literal.
SETUP = "fix: prod broke Monday because "
PUNCHLINE = (
    "the weekend auto-update patched "
    "the bug that was secretly holding everything together"
)

ENTRY = SETUP + PUNCHLINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
