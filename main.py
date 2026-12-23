"""One funny line about a New Year's resolution already broken.

The entry is written to /output/entry.txt when that directory is
available, and always echoed to stdout.
"""

import os

ENTRY = (
    "My resolution was no snacks after midnight; by 12:04 I was "
    "eating cereal from the box like it owed me money."
)


def main() -> None:
    # One line, at most 160 characters.
    assert len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)  # stdout mirrors entry.txt exactly


if __name__ == "__main__":
    main()
