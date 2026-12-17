import os

# Three-word story, then the punchline that makes it land.
TITLE_WORDS = ("Pager", "Became", "Roommate")
PUNCHLINE = "(pays no rent, screams at 3am)"
ENTRY = " ".join((*TITLE_WORDS, PUNCHLINE))


def main():
    # Guard the format before writing: exactly three title words and
    # a single line, so the entry can never drift into two lines.
    assert len(TITLE_WORDS) == 3, "title must be exactly three words"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    # newline="\n" pins LF endings on every platform; utf-8 is explicit.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
