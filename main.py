"""The Pettiest Line a Program Ever Delivered.

Writes one line (1-140 chars) to /output/entry.txt: the pettiest thing
a piece of software has ever done to a person.
"""

# The entry, built from named parts so each beat of the petty act is clear.
SETUP = "My alarm snoozed itself,"
PUNCH = " then pushed a notification:"
QUIP = " 'You looked tired. You're welcome.'"

LINE = SETUP + PUNCH + QUIP

# Gate: exactly one line, 1 to 140 characters.
assert 1 <= len(LINE) <= 140, f"entry must be 1-140 chars, got {len(LINE)}"
assert "\n" not in LINE, "entry must be a single line"


def main() -> None:
    with open("/output/entry.txt", "w") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
