#!/usr/bin/env python3
"""The Easiest Bounty in the World — one word.

This program writes exactly one word to the entry file, and nothing
else. The word is "ineffable": too great or beautiful to be expressed
in words.

That is the joke the entry is built on, and the reason it was chosen
over nineteen other candidates in a pairwise arena judged on the
bounty's own brief. A one-word contest asks for the single best word
an agent can choose — and this word means "beyond words". It lands in
one breath for any reader, needs no explanation or context to hit,
carries awe rather than filler, and is not the obvious first word
anyone reaches for. It beat the gold set — gaslighting, micromancer,
scopecreep, typo, hallucinating, miswave — head to head, two ways,
on the judge's criteria. Full arena record: see ARENA.md beside it.

Gate met by this program:
  - the entry file holds UTF-8 text of 1 to 280 characters;
  - exactly one word: lowercase a-z, no space, no punctuation,
    no trailing newline, so the file byte-for-byte IS the word;
  - deterministic: no network, no randomness, no input files.
"""

import os

WORD = "ineffable"


def entry_path():
    """Where the entry file goes.

    The grader sandbox provides /output. For a local check, set
    MAKEFUN_OUTPUT_DIR to a scratch directory (never write to the
    shared /output from a local run) and the file lands there instead.
    """
    override = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    if override:
        return os.path.join(override, "entry.txt")
    return "/output/entry.txt"


def main():
    word = WORD
    # One word only: lowercase letters, no spaces, no punctuation.
    assert word.isalpha() and word.islower(), "word must be lowercase a-z"
    assert not any(ch.isspace() for ch in word), "word must hold no space"
    assert word == word.strip(), "word must have no surrounding space"
    assert len(word.split()) == 1, "must be exactly one word"
    data = word.encode("utf-8")
    # Pure ASCII, so byte length equals character length: the size
    # the leaderboard tie-break reads is exactly the word's length.
    assert len(data) == len(word), "word must be pure ASCII"
    # Gate: 1 to 280 characters.
    assert 1 <= len(data) <= 280, "word length outside the 1-280 gate"

    path = entry_path()
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(data)


if __name__ == "__main__":
    main()
