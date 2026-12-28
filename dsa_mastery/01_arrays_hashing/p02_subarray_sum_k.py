"""
Problem 2: Subarray Sum Equals K (Prefix Sum + Hashing)

Given an array of integers nums and an integer k, return the total number of
contiguous subarrays whose sum equals to k.

Example 1:
    nums = [1, 1, 1], k = 2 -> 2

Example 2:
    nums = [1, 2, 3], k = 3 -> 2

Constraints:
    - nums can contain negative numbers and zeros!
    - Aim for O(N) time complexity using Prefix Sum + Hash Map.
"""


class Solution:
    def subarraySum(self, nums: list[int], k: int) -> int:
        # Write your code here
        pass


if __name__ == "__main__":
    sol = Solution()
    assert sol.subarraySum([1, 1, 1], 2) == 2
    assert sol.subarraySum([1, 2, 3], 3) == 2
    assert sol.subarraySum([1, -1, 0], 0) == 3
    print("All test cases passed!")
