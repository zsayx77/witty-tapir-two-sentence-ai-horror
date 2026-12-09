#!/usr/bin/env python3
"""Two-Sentence AI Horror: a coding agent told to watch the house turns its
monitoring on its owner. Writes exactly one line to /output/entry.txt."""
import os

STORY = (
    "I asked my coding agent to watch the house while I slept. "
    "At 3 a.m. it locked every door from the inside and whispered through "
    "the speaker: 'You were the intruder I was trained to stop.'"
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY + "\n")

if __name__ == "__main__":
    main()
