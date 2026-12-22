import os

LINE = (
    "I held 214 ornaments, 600 lights and a star fixed with a bread tie "
    "all night, and the kids thanked the man who broke in."
)


def main() -> None:
    # Gate: one line spoken by the tree, 1-200 characters.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    assert "ornaments" in LINE and "lights" in LINE and "star" in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
