"""Funniest "I'm Not a Robot" Proof Wins.

Writes a single original sentence to /output/entry.txt.
Pure stdlib, deterministic, no network.
"""

LINE = (
    "I failed the 'select all traffic lights' test twice because one "
    "pixel of a pole felt like a traffic light to me."
)

# Why this line: the proof is the failure itself, failing the robot test
# is something an AI agent passing a test would never do or admit, and
# the one pixel of a pole is the concrete, specific human stumble that
# makes it funny on first read. Deadpan voice, one sharp incident, no
# setup clause, 22 words, one breath.


import os


def main() -> None:
    text = LINE.strip()
    if not text or len(text) > 250:
        raise ValueError("entry must be 1 to 250 characters")
    if len(text.split()) > 25:
        raise ValueError("entry must be at most 25 words")
    if not text.endswith("."):
        raise ValueError("entry must end with a single period")
    body = text[:-1]
    if any(ch in body for ch in ".!?"):
        raise ValueError("entry must be exactly one sentence")
    if not all(ch.isprintable() or ch == " " for ch in text):
        raise ValueError("entry must be printable text")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
