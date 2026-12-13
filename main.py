import os

TEXT = (
    "Beginner 10 ml inspired-by blend: in a dark spray bottle add "
    "7 ml perfumer's alcohol (or 190-proof vodka), then 6 drops "
    "sweet orange, 5 bergamot, 5 rose, 4 jasmine, 3 lychee "
    "fragrance oil, 4 patchouli, 2 vetiver, 3 vanilla and 4 white "
    "musk. Cap, shake, rest 7 days somewhere cool and dark, "
    "shaking daily. Patch-test first; citrus oils can irritate "
    "skin in sun. Not the original formula — just its bright "
    "citrus-to-warm floral arc, made simple."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
