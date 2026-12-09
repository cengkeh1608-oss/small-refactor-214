import os

ENTRY = "refactor: tidy one import (214 files later, git blame credits me with code from 2019; I accept)"


def main():
    # Gate: one line, 1-140 characters. Fail loudly here rather than
    # shipping an entry the sealed scorer would refuse.
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 140
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
