#!/usr/bin/env python3
"""One-bowl entry: write the exact entry text to /output/entry.txt."""
import os

ENTRY = "4-min 38g-protein bowl: fork-mash 1 can tuna + 150g Greek yogurt, lemon, chili crisp & cucumber; pile on microwave rice, top crushed peanuts—creamy, fiery, crunchy, no cooking."


def main():
    # Gate requires 1-180 chars; fail loudly instead of shipping a bad entry.
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    # Resolve output relative to this file, never the caller's cwd,
    # so the server can run the entrypoint from any directory.
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
