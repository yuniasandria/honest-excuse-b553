"""The Honest Excuse: writes one excuse line to the entry output file."""

import os

LINE = (
    "I kept saying 'almost done' in standup for 4 days. "
    "Almost was doing a lot of work in that sentence. "
    "Actually done by 3."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters.
    assert 1 <= len(LINE) <= 280, "line outside the 1-280 character gate"
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
