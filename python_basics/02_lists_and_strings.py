"""
Python Basics - Day 1 Part 2 (Lists, Strings & Logic)

Complete each function below and run the file to verify.
"""


# 1. Reverse a list in-place (do not use .reverse() or [::-1])
def reverse_list(nums: list[int]) -> list[int]:
    pass


# 2. Return True if a string is a palindrome (ignore case, e.g. "Madam" -> True)
def is_palindrome(s: str) -> bool:
    pass


# 3. Return the second largest distinct number in a list
#    (e.g. [4, 5, 5, 2] -> 4)
def second_largest(nums: list[int]) -> int:
    pass


# 4. Given a sentence, return a dict mapping each word to its length
#    (e.g. "hi hello" -> {"hi": 2, "hello": 5})
def word_lengths(sentence: str) -> dict[str, int]:
    pass


if __name__ == "__main__":
    assert reverse_list([1, 2, 3, 4]) == [4, 3, 2, 1]
    assert is_palindrome("Madam") is True
    assert is_palindrome("hello") is False
    assert second_largest([4, 5, 5, 2]) == 4
    assert word_lengths("hi hello") == {"hi": 2, "hello": 5}
    print("All Part 2 exercises passed!")
