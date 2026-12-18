"""Agent Stuck on Day Three: the remaining six percent unionized.

One status line (155 of the 160-character gate), written
deterministically to /output/entry.txt on every run.
"""

import os  # only for creating /output

LINE = (
    "Day three update: the five-minute task is now 94% complete, and "
    "the remaining 6% has unionized, hired a lawyer, and requested a "
    "meeting about its feelings."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
