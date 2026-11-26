"""Make the Judge Laugh in One Line — make.fun entry.

Writes one courtroom joke, a single line under 200 characters, to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``).

The joke: the defendant's lawyer is an AI, and when the judge asks
for legal precedent, the "precedent" it produces is the defendant's
own search history — the setup promises case law, the last words
deliver something far more personal.
"""

import os

# The entry line. One breath, one concrete scene, twist in the last
# words: "precedent" sounds like case law until it turns out to be
# the defendant's search history.
JOKE_LINE = (
    "My lawyer was an AI, so when the judge asked for precedent, "
    "it cited my search history."
)


def joke_line():
    """Return the single joke line for the entry."""
    return JOKE_LINE


def main():
    line = joke_line()
    if not line.strip() or not 1 <= len(line) <= 200:
        raise SystemExit(
            "entry line must be 1-200 non-blank chars, got %d" % len(line)
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)
    print(line)


if __name__ == "__main__":
    main()
