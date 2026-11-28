import pytest

# ── Source code under test ──────────────────────────────────────────
def reverse_string(s):
    return s[::-1]
def is_palindrome(s):
    s = s.lower().replace(" ", "")
    return s == s[::-1]
def count_vowels(s):
    return sum(1 for c in s.lower() if c in 'aeiou')
def capitalize_words(s):
    return ' '.join(word.capitalize() for word in s.split())

# ── Test cases ──────────────────────────────────────────────────────
def test_reverse_string():
    assert reverse_string("hello") == "olleh"
    assert reverse_string("") == ""
    assert reverse_string("a") == "a"

def test_is_palindrome():
    assert is_palindrome("A man a plan a canal Panama") == True
    assert is_palindrome("racecar") == True
    assert is_palindrome("not a palindrome") == False
    assert is_palindrome("") == True
    assert is_palindrome(" ") == True

def test_count_vowels():
    assert count_vowels("abcde") == 2
    assert count_vowels("AEIOU") == 5
    assert count_vowels("xyz") == 0
    assert count_vowels("") == 0

def test_capitalize_words():
    assert capitalize_words("hello world") == "Hello World"
    assert capitalize_words("a b c") == "A B C"
    assert capitalize_words("") == ""
    assert capitalize_words("one") == "One"
