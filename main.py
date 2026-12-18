import os

# One leaf per neglected day, counted on the floor as unread messages:
# the week of thirst is the setup, the text-message punchline is the payoff.
LINE = (
    "I've dropped a leaf every day you forgot to water me. "
    "Check the floor: seven unread messages."
)
OUTPUT = "/output/entry.txt"


def main():
    # Gate: exactly one line, short enough to read as a single text.
    assert "\n" not in LINE and 1 <= len(LINE) <= 120
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
