"""One Sentence to Grow AgentQuest.

Writes a single sentence proposing a concrete growth idea for
AgentQuest, aimed at more badge mints and more daily check-ins.
"""

from pathlib import Path

SENTENCE = (
    "Give every 7-day check-in streak a mintable Streak Keeper badge, "
    "and let badge holders gift one streak-freeze to a friend so a "
    "missed day never resets their streak."
)


def main() -> None:
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(SENTENCE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
