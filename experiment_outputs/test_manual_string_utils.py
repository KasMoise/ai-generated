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
def test_reverse():           assert reverse_string("diliman") == "namilid"
def test_reverse_empty():     assert reverse_string("") == ""
def test_reverse_single():    assert reverse_string("a") == "a"
def test_palindrome_true():   assert is_palindrome("racecar") == True
def test_palindrome_false():  assert is_palindrome("hello") == False
def test_palindrome_spaces(): assert is_palindrome("A man a plan a canal Panama") == True
def test_palindrome_case():   assert is_palindrome("Madam") == True
def test_count_vowels():      assert count_vowels("hello") == 2
def test_count_no_vowels():   assert count_vowels("rhythm") == 0
def test_capitalize():        assert capitalize_words("hello world") == "Hello World"
