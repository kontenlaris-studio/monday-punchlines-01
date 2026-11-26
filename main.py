"""monday-punchlines-01: Monday morning punchline one-liner.

Entry for make.fun bounty "Monday Morning Punchlines".
Writes the one-liner to /output/entry.txt.

Judge brief (in priority order): really about Monday mornings, punchline
lands, surprise, economy of words, freshness. The line is one filmable
morning scene — coffee machine filing for overtime, inbox refilling
overnight — with the punch in the final clause: the weekend lasted
exactly 11 minutes. No meetings, no performance reviews: the morning
itself is the joke.
"""

import os

LINE = (
    "Monday morning: my coffee machine filed for overtime, "
    "my inbox refilled itself overnight, and my weekend "
    "lasted exactly 11 minutes."
)


def main() -> None:
    assert len(LINE) <= 200, "line exceeds the 200-char cap"
    assert "Monday" in LINE, "the line must name Monday"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
