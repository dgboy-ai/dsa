"""
================================================================================
COMMIT 45 - DAY 1 BLUEPRINT (4 PROBLEMS - LEETCODE STYLE)
================================================================================
Problems:
  1. Majority Element-I (LeetCode 169)
  2. Kadane's Algorithm / Maximum Subarray (LeetCode 53)
  3. Majority Element-II (LeetCode 229)
  4. Maximum Product Subarray (LeetCode 152)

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
# 1. Majority Element-I (LeetCode 169)
# ==============================================================================
# Given an array `nums` of size `n`, return the majority element.
# The majority element is the element that appears more than `floor(n / 2)` times.
# You may assume that the majority element always exists in the array.
#
# Example 1:
#     nums = [3, 2, 3] -> 3
# Example 2:
#     nums = [2, 2, 1, 1, 1, 2, 2] -> 2
#
# Constraints:
#     - 1 <= n <= 5 * 10^4
#     - Step 1: Solve in O(N) time, O(N) space using a Hash Map.
#     - Follow-up (Optimal): Solve in O(N) time, O(1) space (Boyer-Moore Voting).
# ------------------------------------------------------------------------------
# class Solution1:
#     def majorityElement(self, nums: list[int]) -> int:
#         seen = {}
#         for i in nums:
#           seen[i]=seen.get(i,0)+1
#         for j in seen:
#           if seen[j]>(len(nums)//2):
#             return j
# #
# s1 = Solution1()
# check("1a. majorityElement", s1.majorityElement([3, 2, 3]), 3)
# check("1b. majorityElement", s1.majorityElement([2, 2, 1, 1, 1, 2, 2]), 2)
# check("1c. majorityElement", s1.majorityElement([1]), 1)


# ==============================================================================
# 2. Kadane's Algorithm / Maximum Subarray (LeetCode 53)
# ==============================================================================
# Given an integer array `nums`, find the contiguous subarray (containing at
# least one number) which has the largest sum and return its sum.
#
# Example 1:
#     nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4] -> 6  (subarray [4, -1, 2, 1])
# Example 2:
#     nums = [1] -> 1
# Example 3:
#     nums = [-5, -2, -8] -> -2  (Watch out for all-negative arrays!)
#
# Constraints:
#     - 1 <= len(nums) <= 10^5
#     - Aim for O(N) time, O(1) space using Kadane's Algorithm.
# ------------------------------------------------------------------------------
# class Solution2:
#     def maxSubArray(self, nums: list[int]) -> int:
#         prefix = 0
#         maxi = float('-inf')
#         for i in nums:
#           prefix=prefix+i
#           if maxi>prefix:
#             pass
#           else:
#             maxi = prefix
#           if prefix < 0:
#             prefix=0
#         return maxi

# s2 = Solution2()
# check("2a. maxSubArray", s2.maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4]), 6)
# check("2b. maxSubArray", s2.maxSubArray([1]), 1)
# check("2c. maxSubArray", s2.maxSubArray([-5, -2, -8]), -2)


# ==============================================================================
# 3. Majority Element-II (LeetCode 229)
# ==============================================================================
# Given an integer array `nums` of size `n`, find all elements that appear
# more than `floor(n / 3)` times. Return the answer in any order.
#
# Example 1:
#     nums = [3, 2, 3] -> [3]
# Example 2:
#     nums = [1, 2] -> [1, 2]
# Example 3:
#     nums = [1] -> [1]
#
# Constraints:
#     - 1 <= n <= 5 * 10^4
#     - Step 1: Solve in O(N) time, O(N) space using a Hash Map.
#     - Follow-up (Optimal): Solve in O(N) time, O(1) space (at most 2 candidates!).
# ------------------------------------------------------------------------------
# class Solution3:
#     def majorityElement(self, nums: list[int]) -> list[int]:
#         pass
#
# s3 = Solution3()
# r3a = s3.majorityElement([3, 2, 3])
# r3b = s3.majorityElement([1, 2])
# r3c = s3.majorityElement([1, 1, 1, 3, 3, 2, 2, 2])
# check("3a. majorityElementII", sorted(r3a) if r3a is not None else None, [3])
# check("3b. majorityElementII", sorted(r3b) if r3b is not None else None, [1, 2])
# check("3c. majorityElementII", sorted(r3c) if r3c is not None else None, [1, 2])


# ==============================================================================
# 4. Maximum Product Subarray (LeetCode 152)
# ==============================================================================
# Given an integer array `nums`, find a contiguous non-empty subarray within
# the array that has the largest product, and return the product.
#
# Example 1:
#     nums = [2, 3, -2, 4] -> 6  (subarray [2, 3])
# Example 2:
#     nums = [-2, 0, -1] -> 0
# Example 3:
#     nums = [-2, 3, -4] -> 24  (two negatives make a positive!)
#
# Constraints:
#     - 1 <= len(nums) <= 2 * 10^4
#     - Aim for O(N) time, O(1) space.
# ------------------------------------------------------------------------------
# class Solution4:
#     def maxProduct(self, nums: list[int]) -> int:
#         pass
#
# s4 = Solution4()
# check("4a. maxProduct", s4.maxProduct([2, 3, -2, 4]), 6)
# check("4b. maxProduct", s4.maxProduct([-2, 0, -1]), 0)
# check("4c. maxProduct", s4.maxProduct([-2, 3, -4]), 24)


if __name__ == "__main__":
    # print("Commit 45 Day 1 ready! Uncomment any problem block (Ctrl + /) and press Run.")
    pass
