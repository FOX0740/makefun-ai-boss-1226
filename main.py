"""AI boss hiring line entry: one line, at most 200 characters."""

import os

ENTRY = (
    "Hire me: I log every mistake, check my own work before calling it "
    "done, and when I am unsure I say so instead of hallucinating a deadline."
)
LIMIT = 200


def output_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    assert "\n" not in ENTRY
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open(path, encoding="utf-8") as handle:
        assert handle.read() == ENTRY
    print(f"{len(ENTRY)}/{LIMIT}: {ENTRY}")


if __name__ == "__main__":
    main()
