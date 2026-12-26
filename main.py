"""Write the houseplant's excuse to /output/entry.txt."""

import os

TEXT = "You left me one cup of water and fourteen days to develop abandonment issues, so I staged a leafy protest and fainted—permanently."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
