#!/usr/bin/env python3
"""Write one growth idea for AgentQuest to /output/entry.txt."""

import os

SENTENCE = (
    "Add a streak badge that mints after seven straight daily check-ins, "
    "with the live streak shown on the profile, so each check-in is visible "
    "progress and a missed day restarts the count, pulling users back daily "
    "to keep the mint in reach."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
