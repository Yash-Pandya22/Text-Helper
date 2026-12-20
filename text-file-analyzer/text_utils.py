"""Word cleaning, counting and email extraction (user-defined module, functions only)."""
import re
import string

# user@domain.tld  - made-up addresses such as info@example.com are matched too
EMAIL_PATTERN = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")

# ASCII punctuation plus common typographic marks (curly quotes, dashes, ellipsis)
PUNCTUATION = string.punctuation + "\u201c\u201d\u2018\u2019\u2014\u2013\u2026\u00ab\u00bb"


def find_emails(text):
    """Return the email IDs in order of first appearance, without duplicates (list of str)."""
    found = []
    for address in EMAIL_PATTERN.findall(text):
        if address not in found:
            found.append(address)
    return found


def remove_emails(text):
    """Replace every email ID by a space so neighbouring words do not stick together."""
    return EMAIL_PATTERN.sub(" ", text)


def clean_word(token):
    """Lower-case a token and strip punctuation from both ends ('Python,' -> 'python')."""
    return token.strip(PUNCTUATION).lower()


def get_words(text):
    """Rules: remove emails first, ignore case, ignore punctuation around words."""
    words = []
    for token in remove_emails(text).split():
        word = clean_word(token)
        if word:                      # a token such as '--' becomes empty and is skipped
            words.append(word)
    return words


def count_lines(text):
    return len(text.splitlines())


def count_characters(text):
    """Every character counts: letters, spaces, punctuation and newlines."""
    return len(text)


def unique_words(words):
    return sorted(set(words))


def word_frequency(words):
    """dictionary {word: number of occurrences}"""
    freq = {}
    for word in words:
        freq[word] = freq.get(word, 0) + 1
    return freq


def top_words(freq, n=5):
    """The n most frequent words as (word, count) tuples; ties are broken alphabetically."""
    return sorted(freq.items(), key=lambda pair: (-pair[1], pair[0]))[:n]


def occurrences(freq, word):
    """Number of times a word occurs (the search word is cleaned the same way as the text)."""
    return freq.get(clean_word(word), 0)
