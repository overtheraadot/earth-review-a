#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — make.fun entry (account A / overtheraa).

Writes a single one-line 1-star review of Planet Earth to /output/entry.txt.

Gate (from the kit's RULES.txt): /output/entry.txt must be UTF-8 text of
1 to 159 characters, not only whitespace, one line. The program is fully
deterministic: the same review on every run.
"""

import os

REVIEW = (
    "One star. Lovely planet, terrible management \u2014 the heating's been "
    "stuck on since the Industrial Revolution and the basement's flooding."
)


def main() -> None:
    text = REVIEW.strip()
    assert "\n" not in text, "review must be a single line"
    assert 1 <= len(text) <= 159, f"review is {len(text)} chars, must be 1-159"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
