import os

# One Word for Monday: a single replacement name for Monday.
# "Primeday" -- prime = first in rank, brisk and upbeat, and it keeps
# the -day shape of every weekday so it drops into any sentence
# where "Monday" used to sit.
WORD = "Primeday"


def main():
    # Gate self-check: 1-20 characters, exactly one word, no whitespace.
    assert 1 <= len(WORD) <= 20, "entry must be 1-20 characters"
    assert WORD.split() == [WORD], "entry must be a single word"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(WORD)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
