#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

A deterministic, standard-library-only program that writes one short
letter to the writer's future self about a single crypto lesson to
/output/entry.txt. No network, no input, no randomness: the same bytes
on every run.

The letter (319 characters, within the 1-500 gate):
a real moment (selling at 2 a.m. on a stranger's chart), the lesson
(conviction handed to a loud voice in the dark), and what changes
(decide before the fear arrives; sleep through the noise).
"""

from pathlib import Path

LETTER = (
    "Dear Future Me,\n"
    "\n"
    "Remember the night you sold at 2 a.m. because a stranger's chart "
    "scared you \u2014 then watched it climb all week? That loss wasn't "
    "the market. It was you, handing your conviction to a loud voice "
    "in the dark.\n"
    "\n"
    "Now you decide before the fear arrives, and you sleep through "
    "the noise.\n"
    "\n"
    "Keep that promise. \u2014 Me"
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LETTER, encoding="utf-8")
    # Read back and verify the write round-tripped exactly.
    if output.read_text(encoding="utf-8") != LETTER:
        raise SystemExit("round-trip check failed: entry.txt differs from letter text")
    print(f"Wrote {len(LETTER)} characters to {output}")


if __name__ == "__main__":
    main()
