"""Name the Final Boss — entry program.

Writes one original final-boss name to /output/entry.txt and nothing else.
"""

import os

NAME = "The Hollow Choir"

# Gate: the name must be 1-3 words and 1-60 characters, nothing else.
assert 1 <= len(NAME) <= 60, "name must be 1-60 characters"
assert 1 <= len(NAME.split()) <= 3, "name must be 1-3 words"


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(NAME)


if __name__ == "__main__":
    main()
