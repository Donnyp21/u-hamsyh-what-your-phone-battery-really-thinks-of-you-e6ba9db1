"""What Your Phone Battery Really Thinks of You.

Revision (2026-12-14 radar run): kept the deadpan witness voice and
the specific detail (214 sunset photos), sharpened the final clause
into a threat the reader actually feels -- the photos die with it.
25 words exactly, one line.
"""

LINE = (
    "Three percent left, and you spent me on 214 photos of one sunset "
    "you'll never post. I die as I lived: holding your memories hostage."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "line must fit the 200-character cap"
    assert len(LINE.split()) <= 25, "line must be 25 words or fewer"
    assert "\n" not in LINE, "one line only"
    print(LINE)


if __name__ == "__main__":
    main()
