"""Taste of Home: One Line, One Trick.

Writes one home recipe line to /output/entry.txt: a named dish and the
single trick that makes it taste like home.
"""

import os

ENTRY = (
    "Mum's nasi goreng: cold leftover rice left untouched 30 seconds in "
    "a smoking wok with a tablespoon of sambal oil, grains crisping in "
    "sweet chilli smoke — Dad hovering, plate ready, 'just checking.'"
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise ValueError(f"entry must be 1-200 characters, got {len(ENTRY)}")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
