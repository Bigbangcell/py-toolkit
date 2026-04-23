"""String utility functions."""


def reverse_string(s: str) -> str:
    return s[::-1]


def capitalize_words(s: str) -> str:
    return " ".join(word.capitalize() for word in s.split())


def count_vowels(s: str) -> int:
    return sum(1 for c in s.lower() if c in "aeiou")
