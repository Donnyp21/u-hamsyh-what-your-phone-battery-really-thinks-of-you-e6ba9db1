"""What Your Phone Battery Really Thinks of You.

Revision (2026-12-14 radar run): kept the deadpan witness voice and
the specific detail (214 sunset photos), replaced the passive
hostage line with a direct ultimatum -- two clipped commands, then
the threat the reader actually feels: the memories die with it.
24 words, one line.
"""

LINE = (
    "Three percent left, and you spent me on 214 photos of one sunset "
    "you'll never post. Charger. Now. Or your memories die with me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "line must fit the 200-character cap"
    assert len(LINE.split()) <= 25, "line must be 25 words or fewer"
    assert "\n" not in LINE, "one line only"
    print(LINE)


if __name__ == "__main__":
    main()
