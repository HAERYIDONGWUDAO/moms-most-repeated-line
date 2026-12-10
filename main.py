#!/usr/bin/env python3
"""Entry for make.fun's "Your Mom's Most Repeated Line" bounty."""
import os

ENTRY = '吃了吗？别骗我，你声音听着就饿——我给你寄饺子，冰箱里上次那袋速冻的不算吃饭。'
MAX_CHARS = 200


def main():
    assert ENTRY.strip(), "entry must not be empty"
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit is {MAX_CHARS}"
    assert "\n" not in ENTRY, "entry must be a single line"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


# Entry gate validated above before writing /output/entry.txt.
if __name__ == "__main__":
    assert ENTRY.strip() and "\n" not in ENTRY.strip()
    main()
