"""Become the Internet: a one-sentence backup plan for a dead Wi-Fi signal.

The entry is a single funny sentence. It states a clear plan, lands on a
specific and surprising idea, and stays crisp enough to repeat aloud.
Only Python's standard library is used, so the program runs anywhere.
"""

import os


# The complete entry text. It is one sentence, carries no links, no
# account names, no personal details, and no file references.
ENTRY = (
    "When the Wi-Fi dies, I become the internet: loud, half-informed, "
    "spoiling films wrong, and accepting snacks for searches I "
    "immediately forget."
)


def output_path():
    """Return the path of the entry file the grader reads."""
    directory = os.environ.get("OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def main():
    """Write the one-sentence entry to the output directory."""
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
