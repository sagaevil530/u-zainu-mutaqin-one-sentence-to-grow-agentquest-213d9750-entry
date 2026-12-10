"""One sentence to grow AgentQuest.

The program writes a single growth idea for AgentQuest to
/output/entry.txt: a streak badge that rewards seven consecutive
daily check-ins, with the live streak visible on the profile so
every check-in is progress and a missed day restarts the count.

The output is fixed: the same sentence on every run, no input,
no randomness, no network access.
"""

import os

IDEA = (
    "Add a streak badge to AgentQuest that mints after seven "
    "consecutive daily check-ins, with the live streak on the user's "
    "profile so each check-in shows progress and a missed day wipes "
    "it, keeping users checking in daily to avoid losing it."
)

OUTPUT = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    directory = os.path.dirname(OUTPUT)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as out:
        out.write(IDEA)


if __name__ == "__main__":
    main()
