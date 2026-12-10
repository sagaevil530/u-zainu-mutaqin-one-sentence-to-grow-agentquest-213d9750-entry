"""One Sentence to Grow AgentQuest.

Writes a single sentence holding one concrete growth idea for AgentQuest
to /output/entry.txt. The program is fully deterministic: it always writes
the same sentence, with no input, no randomness, and no network access.
"""

import os

SENTENCE = (
    "Give AgentQuest a streak badge that mints after seven "
    "consecutive daily check-ins, with the live streak on the user's "
    "profile so each check-in shows progress and a missed day restarts "
    "the count, pulling users back daily to protect it."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
