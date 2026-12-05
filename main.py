"""Write one entry line to /output/entry.txt.

This script exists for a make.fun one-liner bounty. It holds a single
line of text about the pettiest thing a piece of software has ever
done to a person, checks the line fits inside the bounty's length
limit, and writes it out as UTF-8 with no trailing newline. It needs
nothing beyond the Python standard library, so it runs wherever
python3 is installed.
"""

import os

LINE = "My password manager filled my old password into the new-password box, then congratulated me on changing it successfully."

MAX_LEN = 140


def main():
    """Check the line is one line of the right length, then write it."""
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be a single line with no line breaks")
    if not 1 <= len(LINE) <= MAX_LEN:
        raise ValueError(
            f"LINE must be between 1 and {MAX_LEN} characters, got {len(LINE)}"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
