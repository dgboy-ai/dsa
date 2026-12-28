"""
Problem 1: Valid Anagram (Hashing / Frequency Map)

Given two strings s and t, return True if t is an anagram of s, and False otherwise.
An Anagram is a word or phrase formed by rearranging the letters of a different word or phrase,
typically using all the original letters exactly once.

Example 1:
    s = "anagram", t = "nagaram" -> True

Example 2:
    s = "rat", t = "car" -> False

Constraints:
    - Aim for O(N) time complexity using a dictionary (no sorted()).
"""


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sen1 = {}
        sen2 = {}
        for i in range(len(s)):
            if s[i] in sen1:
                sen1[s[i]]+=1
            else:
                sen1[s[i]]=1
        for j in range(len(t)):
            if t[j] in sen2:
                sen2[t[j]]+=1
            else:
                sen2[t[j]]=1
        if len(sen1)==len(sen2):
            for i in sen1:
                if (i in sen2 and sen1[i]==sen2[i]):
                    pass
                else:
                    return False
            return True
        else:
            return False


if __name__ == "__main__":
    sol = Solution()
    assert sol.isAnagram("anagram", "nagaram") is True
    assert sol.isAnagram("rat", "car") is False
    assert sol.isAnagram("a", "ab") is False
    print("All test cases passed!")
