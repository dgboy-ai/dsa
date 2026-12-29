"""
Problem 4: Group Anagrams (Hashing + Grouping)

Given an array of strings strs, group the anagrams together.
You can return the answer in any order.

Example 1:
    strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
    -> [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]

Example 2:
    strs = [""] -> [[""]]

Hint:
    - Use `from collections import defaultdict` -> `groups = defaultdict(list)`
    - What immutable key do all anagrams share?
"""


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        seen = {}
        ans = []
        for i in strs:
            j = i
            sortedkey = "".join(sorted(i))
            if sortedkey in seen:
                seen[sortedkey].append(j)
            else:
                seen[sortedkey]=[j]
        for a in seen.values():
            ans.append(a)
        return ans
            



if __name__ == "__main__":
    sol = Solution()
    res = sol.groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    normalized = sorted([sorted(group) for group in res])
    assert normalized == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]
    assert sol.groupAnagrams([""]) == [[""]]
    print("All test cases passed!")
