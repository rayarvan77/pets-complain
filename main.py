"""Pets Complain: One Line, One Laugh — make.fun entry.

One line in a dog's voice, airing a grievance about its human.
Written to /output/entry.txt. Same output on every run.
"""
import os

LINE = (
    "I waited by the door all day. He came home, looked right past me, "
    'and said "who\'s a good boy?" to the delivery guy.'
)
LIMIT = 140


def check(line):
    if not line:
        raise ValueError("empty line")
    if line != line.strip():
        raise ValueError("stray whitespace at an end")
    if "\n" in line or "\r" in line:
        raise ValueError("must be exactly one line")
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"must fit 1-{LIMIT} characters")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("control characters not allowed")
    if "  " in line:
        raise ValueError("double space found")
    if "good boy" not in line:
        raise ValueError("the grievance needs its punchline")
    if "delivery guy" not in line:
        raise ValueError("the betrayal needs its witness")


def run():
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    run()
