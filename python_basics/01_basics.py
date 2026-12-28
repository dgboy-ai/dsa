"""
Python Basics - Day 1 Warm-up

Complete each function below and run the file to verify.
"""


# 1. Return the sum of all even numbers in a list
def sum_even(nums: list[int]) -> int:
    sum = 0
    for i in nums:
        if i%2==0:
            sum=sum+i
    return sum


# 2. Return the largest number in a list (without using max())
def find_max(nums: list[int]) -> int:
    large=0
    for i in nums:
        if i>large:
            large=i
    return large


# 3. Count how many times each character appears in a string and return a dict
def char_count(s: str) -> dict[str, int]:
    seen = {}
    for i in range(len(s)):
        if s[i] in seen:
            seen[s[i]]+=1
        else:
            seen[s[i]]=1
    return seen


# 4. Return a new list with duplicates removed (preserve order)
def remove_duplicates(nums: list[int]) -> list[int]:
    seen = set()
    ans=[]
    for i in nums:
        if i not in seen:
            ans.append(i)
            seen.add(i)
    return ans




if __name__ == "__main__":
    assert sum_even([1, 2, 3, 4, 5, 6]) == 12
    assert find_max([3, 9, 2, 15, 6]) == 15
    assert char_count("aabbc") == {"a": 2, "b": 2, "c": 1}
    assert remove_duplicates([1, 2, 2, 3, 1, 4]) == [1, 2, 3, 4]
    print("All Python basics passed!")
