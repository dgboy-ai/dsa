"""
================================================================================
COMMIT 45 - DAY 2 BLUEPRINT (4 PROBLEMS - LEETCODE STYLE)
================================================================================
Problems:
  1. Sort an array of 0's, 1's and 2's / Sort Colors (LeetCode 75)
  2. 3 Sum (LeetCode 15)
  3. Next Permutation (LeetCode 31)
  4. 4 Sum (LeetCode 18)  [Pro on TUF - practice here or on LeetCode!]

HOW TO USE:
  1. Press the Run button right now -> runs cleanly with zero errors.
  2. Highlight any problem's `class Solution:` + `check(...)` lines and press
     Ctrl + / (in VS Code) to uncomment it.
  3. Replace `pass` with your solution and press Run to see [PASS] / [FAIL]!
================================================================================
"""


def check(label: str, actual, expected) -> None:
    """Safe test helper: prints PASS / FAIL / TODO without raising AssertionError."""
    if actual is None:
        print(f"[TODO] {label} (still returning None)")
    elif actual == expected:
        print(f"[PASS] {label}")
    else:
        print(f"[FAIL] {label} -> got {actual!r}, expected {expected!r}")


# ==============================================================================
# 1. Sort an array of 0's, 1's and 2's / Sort Colors (LeetCode 75)
# ==============================================================================
# Given an array `nums` with `n` objects colored red (0), white (1), or blue (2),
# sort them in-place so that objects of the same color are adjacent (0s, 1s, 2s).
# Return `nums` here so `check()` can verify it (in LeetCode, modify in-place).
#
# Example 1:
#     nums = [2, 0, 2, 1, 1, 0] -> [0, 0, 1, 1, 2, 2]
# Example 2:
#     nums = [2, 0, 1] -> [0, 1, 2]
#
# Constraints:
#     - Do NOT use built-in `.sort()` or `sorted()`.
#     - Step 1: Count 0s, 1s, 2s and overwrite (O(N) time, 2 passes).
#     - Optimal: Dutch National Flag algorithm (3 pointers: low, mid, high — 1 pass!).
# ------------------------------------------------------------------------------
# class Solution1:
#     def sortColors(self, nums: list[int]) -> list[int]:
#         pass
#
# s1 = Solution1()
# check("1a. sortColors", s1.sortColors([2, 0, 2, 1, 1, 0]), [0, 0, 1, 1, 2, 2])
# check("1b. sortColors", s1.sortColors([2, 0, 1]), [0, 1, 2])
# check("1c. sortColors", s1.sortColors([0]), [0])


# ==============================================================================
# 2. 3 Sum (LeetCode 15)
# ==============================================================================
# Given an integer array `nums`, return all unique triplets `[nums[i], nums[j],
# nums[k]]` such that `i != j`, `i != k`, `j != k`, and `nums[i] + nums[j] +
# nums[k] == 0`. Notice that the solution set must NOT contain duplicate triplets.
#
# Example 1:
#     nums = [-1, 0, 1, 2, -1, -4] -> [[-1, -1, 2], [-1, 0, 1]]
# Example 2:
#     nums = [0, 1, 1] -> []
# Example 3:
#     nums = [0, 0, 0] -> [[0, 0, 0]]
#
# Hint:
#     - Sort `nums` first! Then fix `i`, and run Two Sum Sorted (two pointers!)
#       on the rest, skipping duplicate values.
#     - Aim for O(N^2) time, O(1) extra space.
# ------------------------------------------------------------------------------
# class Solution2:
#     def threeSum(self, nums: list[int]) -> list[list[int]]:
#         pass
#
# s2 = Solution2()
# r2a = s2.threeSum([-1, 0, 1, 2, -1, -4])
# r2b = s2.threeSum([0, 1, 1])
# r2c = s2.threeSum([0, 0, 0])
# check("2a. threeSum", sorted([sorted(t) for t in r2a]) if r2a is not None else None, [[-1, -1, 2], [-1, 0, 1]])
# check("2b. threeSum", r2b, [])
# check("2c. threeSum", r2c, [[0, 0, 0]])


# ==============================================================================
# 3. Next Permutation (LeetCode 31)
# ==============================================================================
# Given an array of integers `nums`, rearrange it into its lexicographically
# next greater permutation in-place. If no greater permutation exists (descending
# order), rearrange it into the lowest possible order (sorted ascending).
# Return `nums` here so `check()` can verify it.
#
# Example 1:
#     nums = [1, 2, 3] -> [1, 3, 2]
# Example 2:
#     nums = [3, 2, 1] -> [1, 2, 3]
# Example 3:
#     nums = [1, 1, 5] -> [1, 5, 1]
#
# Hint (3-Step Pattern):
#     1. Find first index `i` from right where `nums[i] < nums[i + 1]` (break point).
#     2. Swap `nums[i]` with the smallest element > `nums[i]` on its right.
#     3. Reverse everything to the right of `i`.
#     - Aim for O(N) time, O(1) space.
# ------------------------------------------------------------------------------
# class Solution3:
#     def nextPermutation(self, nums: list[int]) -> list[int]:
#         pass
#
# s3 = Solution3()
# check("3a. nextPermutation", s3.nextPermutation([1, 2, 3]), [1, 3, 2])
# check("3b. nextPermutation", s3.nextPermutation([3, 2, 1]), [1, 2, 3])
# check("3c. nextPermutation", s3.nextPermutation([1, 1, 5]), [1, 5, 1])


# ==============================================================================
# 4. 4 Sum (LeetCode 18)  [Pro on TUF]
# ==============================================================================
# Given an array `nums` of `n` integers and an integer `target`, return all
# unique quadruplets `[nums[a], nums[b], nums[c], nums[d]]` such that
# `a, b, c, d` are distinct and `nums[a] + nums[b] + nums[c] + nums[d] == target`.
#
# Example 1:
#     nums = [1, 0, -1, 0, -2, 2], target = 0
#     -> [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]]
# Example 2:
#     nums = [2, 2, 2, 2, 2], target = 8 -> [[2, 2, 2, 2]]
#
# Constraints:
#     - Same pattern as 3 Sum: sort + fix `i` and `j`, then Two Pointers for `k, l`!
#     - Aim for O(N^3) time, O(1) extra space.
# ------------------------------------------------------------------------------
# class Solution4:
#     def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
#         pass
#
# s4 = Solution4()
# r4a = s4.fourSum([1, 0, -1, 0, -2, 2], 0)
# r4b = s4.fourSum([2, 2, 2, 2, 2], 8)
# check("4a. fourSum", sorted([sorted(q) for q in r4a]) if r4a is not None else None, [[-2, -1, 1, 2], [-2, 0, 0, 2], [-1, 0, 0, 1]])
# check("4b. fourSum", r4b, [[2, 2, 2, 2]])


if __name__ == "__main__":
    print("Commit 45 Day 2 ready! Uncomment any problem block (Ctrl + /) and press Run.")
