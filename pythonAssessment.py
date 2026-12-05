"""Analyze a news article's words, paragraphs, and sentences."""

from __future__ import annotations

import argparse
import re
from collections import Counter
from pathlib import Path


WORD_PATTERN = re.compile(r"[^\W\d_]+(?:['’][^\W\d_]+)*", re.UNICODE)


def _words(text: str) -> list[str]:
    return WORD_PATTERN.findall(text)


def count_specific_word(text: str, search_word: str) -> int:
    """Count case-insensitive matches of a word, ignoring surrounding punctuation."""
    search_words = _words(search_word)
    if len(search_words) != 1:
        return 0

    target = search_words[0].casefold()
    count = 0
    for word in _words(text):
        if word.casefold() == target:
            count += 1
    return count


def identify_most_common_word(text: str) -> str | None:
    """Return the most frequent word, or None when there are no words."""
    words = _words(text)
    if not words:
        return None

    return Counter(word.casefold() for word in words).most_common(1)[0][0]


def calculate_average_word_length(text: str) -> float:
    """Return the mean number of letters per word, excluding punctuation."""
    words = _words(text)
    if not words:
        return 0.0

    return sum(len(word.replace("'", "").replace("’", "")) for word in words) / len(words)


def count_paragraphs(text: str) -> int:
    """Count non-empty text blocks separated by one or more blank lines."""
    paragraphs = [block for block in re.split(r"\n\s*\n", text.strip()) if block.strip()]
    return len(paragraphs) if paragraphs else 1


def count_sentences(text: str) -> int:
    """Count sentence-ending punctuation groups; empty text has one sentence."""
    if not text.strip():
        return 1

    sentence_count = 0
    index = 0
    while index < len(text):
        if text[index] in ".!?":
            sentence_count += 1
            while index < len(text) and text[index] in ".!?":
                index += 1
        else:
            index += 1
    return sentence_count


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze a news article.")
    parser.add_argument("article_file", nargs="?", help="Path to a UTF-8 article text file")
    parser.add_argument("--word", help="Word to count in the article")
    args = parser.parse_args()

    if args.article_file:
        article = Path(args.article_file).read_text(encoding="utf-8")
    else:
        article = input("Enter the article text: ")

    search_word = args.word if args.word is not None else input("Word to count: ")

    print(f"Count of '{search_word}': {count_specific_word(article, search_word)}")
    print(f"Most common word: {identify_most_common_word(article)}")
    print(f"Average word length: {calculate_average_word_length(article):.2f}")
    print(f"Paragraph count: {count_paragraphs(article)}")
    print(f"Sentence count: {count_sentences(article)}")


if __name__ == "__main__":
    main()