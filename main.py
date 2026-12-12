"""Your Dog's One-Line Yelp Review of Living With You.

Writes the single entry line (at most 199 characters) to
/output/entry.txt for the make.fun bounty scorer.
"""

import os

ENTRY = "★★★★☆ Chef eats rotisserie chicken over the sink, calls my stare 'begging,' hides my pill in cheese like I can't count — then saves me the skin. Would renew forever."


def main() -> None:
    # Gate: one line, 1 to 199 characters, never only white space.
    assert ENTRY.strip() and 1 <= len(ENTRY) <= 199, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
