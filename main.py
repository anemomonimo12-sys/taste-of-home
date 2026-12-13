"""Taste of Home: One Line, One Trick.

Writes one home recipe line to /output/entry.txt: a named dish and the
single trick that makes it taste like home.
"""

import os

ENTRY = (
    "Mum's nasi goreng: cold leftover rice fried in a spoon of last "
    "night's sambal oil till the edges crackle and sweet smoke fills "
    "the kitchen — Dad already hovering, plate in hand, 'just checking.'"
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
