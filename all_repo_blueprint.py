# """
# ================================================================================
# ALL REPO QUESTIONS - COMPLETE PRACTICE BLUEPRINT (53 PROBLEMS)
# ================================================================================
# Covers every question across:
#   - python_basics/
#   - itm_training/ & itm_training/hashing/
#   - My Programs/ (day 5-9, binary serach, hashes, two, sorting, greed)
#   - dsa_mastery/

# (Empty placeholder files b9.py, b10.py, h5.py, g2.py are omitted.)

# HOW TO USE:
#   1. Press the Run button right now -> runs cleanly with zero errors.
#   2. Pick any problem below, highlight its commented code + check() lines,
#      and press Ctrl + / (in VS Code) to uncomment it.
#   3. Replace `pass` with your solution and press Run to see [PASS] / [FAIL]!
#      (No `assert` crashes — even unfinished `pass` functions won't error!)
# ================================================================================
# """


def check(label: str, actual, expected) -> None:
    """Safe test helper: prints PASS / FAIL / TODO without raising AssertionError."""
    if actual is None:
        print(f"[TODO] {label} (still returning None)")
    elif actual == expected:
        print(f"[PASS] {label}")
    else:
        print(f"[FAIL] {label} -> got {actual!r}, expected {expected!r}")


# ==============================================================================
# SECTION 1: PYTHON BASICS & DIGIT MATH
# ==============================================================================

# ------------------------------------------------------------------------------
# 1. [DONE] Sum of Even Numbers (python_basics/01_basics.py)
# Return the sum of all even numbers in a list.
# Example: [1, 2, 3, 4, 5, 6] -> 12
# ------------------------------------------------------------------------------
# def sum_even(nums: list[int]) -> int:
#     sum=0
#     for i in nums:
#       if i%2==0:
#         sum+=i
#     return sum

# check("1a. sum_even", sum_even([1, 2, 3, 4, 5, 6]), 12)
# check("1b. sum_even", sum_even([1, 3, 5]), 0)


# ------------------------------------------------------------------------------
# 2. [DONE] Find Maximum Without max() (python_basics/01_basics.py)
# Return the largest number in a non-empty list without using built-in max().
# Tip: Handle negative numbers too (initialize with nums[0], not 0!).
# Example: [3, 9, 2, 15, 6] -> 15
# ------------------------------------------------------------------------------
# def find_max(nums: list[int]) -> int:
#     large1=float("-inf")
#     for i in nums:
#       if i>large1:
#         large1=i
#     return large1

# check("2a. find_max", find_max([3, 9, 2, 15, 6]), 15)
# check("2b. find_max", find_max([-10, -3, -20]), -3)


# ------------------------------------------------------------------------------
# 3. [DONE] Character Count (python_basics/01_basics.py)
# Count how many times each character appears in a string and return a dict.
# Example: "aabbc" -> {"a": 2, "b": 2, "c": 1}
# ------------------------------------------------------------------------------
# def char_count(s: str) -> dict[str, int]:
#     seen = {}
#     for i in range(len(s)):
#       if s[i] in seen:
#         seen[s[i]]+=1
#       else:
#         seen[s[i]]=1
#     return seen

# check("3a. char_count", char_count("aabbc"), {"a": 2, "b": 2, "c": 1})
# check("3b. char_count", char_count(""), {})


# ------------------------------------------------------------------------------
# 4. [DONE] Remove Duplicates Preserving Order (python_basics/01_basics.py)
# Return a new list with duplicates removed while keeping the original order.
# Example: [1, 2, 2, 3, 1, 4] -> [1, 2, 3, 4]
# ------------------------------------------------------------------------------
# def remove_duplicates(nums: list[int]) -> list[int]:
#     se = set()
#     for i in nums:
#       if i in se:
#         pass
#       else:
#         se.add(i)
#     return list(se)

# check("4a. remove_duplicates", remove_duplicates([1, 2, 2, 3, 1, 4]), [1, 2, 3, 4])
# check("4b. remove_duplicates", remove_duplicates([]), [])


# ------------------------------------------------------------------------------
# 5. [DONE] Word Lengths (python_basics/02_lists_and_strings.py)
# Given a sentence, return a dict mapping each word to its length.
# Example: "hi hello" -> {"hi": 2, "hello": 5}
# ------------------------------------------------------------------------------
# def word_lengths(sentence: str) -> dict[str, int]:
#     seen = {}
#     le = sentence.split()
#     for i in le:
#       leni = len(i)
#       seen[i]=leni
#     return seen

# check("5a. word_lengths", word_lengths("hi hello"), {"hi": 2, "hello": 5})
# check("5b. word_lengths", word_lengths(""), {})


# ------------------------------------------------------------------------------
# 6. [DONE] Reverse a Number (itm_training/q4.py)
# Reverse the digits of a non-negative integer.
# Example: 1234 -> 4321, 1200 -> 21
# ------------------------------------------------------------------------------
# def reverse_number(n: int) -> int:
#     num = 0
#     while n>0:
#       digit = n%10
#       num=(num*10)+digit
#       n//=10
#     return num
# check("6a. reverse_number", reverse_number(1234), 4321)
# check("6b. reverse_number", reverse_number(1200), 21)


# ------------------------------------------------------------------------------
# 7. [DONE] Palindrome Number (itm_training/q5.py)
# Return True if integer n reads the same forward and backward, else False.
# Example: 121 -> True, 123 -> False
# ------------------------------------------------------------------------------
# def is_palindrome_number(n: int) -> bool:
#     m = str(n)
#     k = 1
#     for i in range(len(m)//2):
#       if m[i]!= m[len(m)-k]:
#         return False
#     return True

# check("7a. is_palindrome_number", is_palindrome_number(121), True)
# check("7b. is_palindrome_number", is_palindrome_number(123), False)


# ------------------------------------------------------------------------------
# 8. [DONE] Count Lucky Digit 7 (itm_training/q6.py)
# Count how many times the digit 7 appears in a positive integer n.
# Example: 71727 -> 3
# ------------------------------------------------------------------------------
# def count_lucky_seven(n: int) -> int:
#     count=0
#     while n>0:
#       digit = n%10
#       if digit==7:
#         count+=1
#       n//=10
#     return count

# check("8a. count_lucky_seven", count_lucky_seven(71727), 3)
# check("8b. count_lucky_seven", count_lucky_seven(123), 0)


# ------------------------------------------------------------------------------
# 9. [DONE] Largest Digit in a Number (itm_training/q7.py)
# Return the largest single digit in integer n.
# Example: 39482 -> 9
# ------------------------------------------------------------------------------
# def largest_digit(n: int) -> int:
#     large=float("-inf")
#     while n>0:
#       digit = n%10
#       if digit>large:
#         large=digit
#       n//=10
#     if large<0:
#       return 0
#     else:
#       return large


# check("9a. largest_digit", largest_digit(39482), 9)
# check("9b. largest_digit", largest_digit(0), 0)


# ------------------------------------------------------------------------------
# 10. [DONE] Count Prime and Composite Digits (itm_training/q2.py)
# Given an integer n, return (prime_digit_count, composite_digit_count).
# Note: 0 and 1 are neither prime nor composite.
# Example: 23456 -> prime: [2, 3, 5] (3), composite: [4, 6] (2) -> (3, 2)
# ------------------------------------------------------------------------------
# def count_prime_composite_digits(n: int) -> tuple[int, int]:
#     prime=0
#     comp=0
#     while n>0:
#       digit = n%10
#       if digit < 2:
#         n//=10
#         continue
#       elif digit==2:
#         prime+=1
#       else:
#         for i in range(2,digit):
#           if digit%i==0:
#             comp+=1
#             break
#         else:
#           prime+=1
#       n//=10
#     l = []
#     l.append(prime)
#     l.append(comp)
#     return tuple(l)
          
# check("10a. count_prime_composite_digits", count_prime_composite_digits(23456), (3, 2))
# check("10b. count_prime_composite_digits", count_prime_composite_digits(101), (0, 0))


# ------------------------------------------------------------------------------
# 11. [DONE] Composite Numbers in Range (itm_training/q.py)
# Return a list of all composite (non-prime, > 1) numbers from 1 to x inclusive.
# Example: x = 10 -> [4, 6, 8, 9, 10]
# ------------------------------------------------------------------------------
# def composite_numbers_up_to(x: int) -> list[int]:
#     ans = []
#     for i in range(3,x+1):
#       for j in range(2,int(i ** 0.5) + 1):
#         if i%j==0:
#           ans.append(i)
#           break
#     return ans

# check("11a. composite_numbers_up_to", composite_numbers_up_to(10), [4, 6, 8, 9, 10])
# check("11b. composite_numbers_up_to", composite_numbers_up_to(3), [])


# ==============================================================================
# SECTION 2: LOOPS, SERIES & PATTERNS (My Programs/day 5 - day 9)
# ==============================================================================

# ------------------------------------------------------------------------------
# 12. [DONE] Countdown 280 to 250 (day 5/p5_01.py)
# Return a list of integers from 280 down to 250 inclusive.
# ------------------------------------------------------------------------------
# def countdown_280_to_250() -> list[int]:
#     ans=[]
#     for i in range(280,249,-1):
#       ans.append(i)
    
#     return ans

# check("12. countdown_280_to_250", countdown_280_to_250(), list(range(280, 249, -1)))


# ------------------------------------------------------------------------------
# 13. [DONE] Alphabet Forward & Reverse (day 5/p5_02.py, p5_03.py)
# Return a tuple of two lists: (['A', ..., 'Z'], ['Z', ..., 'A']).
# ------------------------------------------------------------------------------
# def alphabet_forward_and_reverse() -> tuple[list[str], list[str]]:
#     ans1=[]
#     ans2=[]
#     for i in range(ord('A'), ord('Z') + 1):
#       ans1.append(chr(i))

#     for i in range(ord('Z'), ord('A') - 1,-1):
#       ans2.append(chr(i))
#     return (ans1,ans2)
# check(
#     "13. alphabet_forward_and_reverse",
#     alphabet_forward_and_reverse(),
#     ([chr(c) for c in range(65, 91)], [chr(c) for c in range(90, 64, -1)]),
# )


# ------------------------------------------------------------------------------
# 14. Arithmetic Progression 220 to 730, Step 7 (day 5/p5_04.py)
# Return all numbers from 220 up to 730 following AP with common diff 7.
# ------------------------------------------------------------------------------
# def ap_220_to_730() -> list[int]:
    

# check("14. ap_220_to_730", ap_220_to_730(), list(range(220, 731, 7)))


# ------------------------------------------------------------------------------
# 15. Sum of Squares & Sum of Cubes (day 5/p5_05.py, p5_06.py)
# Return (sum of 1^2..n^2, sum of 1^3..n^3).
# Example: n = 3 -> (1+4+9, 1+8+27) = (14, 36)
# ------------------------------------------------------------------------------
# def sum_squares_and_cubes(n: int) -> tuple[int, int]:
#     a = []
#     sum = 0
#     sum3 = 0
#     for i in range(n+1):
#         sum = sum+(i**2)
#         sum3 = sum3+(i**3)
#     a.append(sum)
#     a.append(sum3)
#     return tuple(a)

# check("15a. sum_squares_and_cubes", sum_squares_and_cubes(3), (14, 36))
# check("15b. sum_squares_and_cubes", sum_squares_and_cubes(1), (1, 1))


# ------------------------------------------------------------------------------
# 16. N-th Fibonacci Number (day 5/p5_07.py)
# Return the n-th Fibonacci number (0-indexed: F(0)=0, F(1)=1, F(2)=1, F(3)=2...).
# Example: n = 6 -> 8
# ------------------------------------------------------------------------------
# def nth_fibonacci(n: int) -> int:
#     pass
#
# check("16a. nth_fibonacci", nth_fibonacci(0), 0)
# check("16b. nth_fibonacci", nth_fibonacci(1), 1)
# check("16c. nth_fibonacci", nth_fibonacci(6), 8)


# ------------------------------------------------------------------------------
# 17. Square Grid Patterns (day 6/day6_1.py - day6_4.py)
# Return the 4 grids as a tuple of lists of space-joined row strings:
#   a) 5x5 of "4"                -> ["4 4 4 4 4", ...]
#   b) 5x5 of squares            -> ["1 4 9 16 25", ...]
#   c) 5x6 of cubes              -> ["1 8 27 64 125 216", ...]
#   d) 5x6 of letters F..K       -> ["F G H I J K", ...]
# ------------------------------------------------------------------------------
# def print_day6_patterns() -> tuple[list[str], list[str], list[str], list[str]]:
#     pass
#
# check(
#     "17. print_day6_patterns",
#     print_day6_patterns(),
#     (
#         ["4 4 4 4 4"] * 5,
#         ["1 4 9 16 25"] * 5,
#         ["1 8 27 64 125 216"] * 5,
#         ["F G H I J K"] * 5,
#     ),
# )


# ------------------------------------------------------------------------------
# 18. Left-Aligned Triangle Patterns (day 7/day7_1.py - day7_4.py)
# Return the 4 triangle patterns as a tuple of lists of row strings:
#   a) 1 / 1 2 / ... / 1 2 3 4 5 6
#   b) A / A B / ... / A B C D E
#   c) 10 / 10 11 / ... / 10 11 12 13 14 15
#   d) A B C D / A B C / A B / A
# ------------------------------------------------------------------------------
# def print_day7_patterns() -> tuple[list[str], list[str], list[str], list[str]]:
#     pass
#
# check(
#     "18. print_day7_patterns",
#     print_day7_patterns(),
#     (
#         ["1", "1 2", "1 2 3", "1 2 3 4", "1 2 3 4 5", "1 2 3 4 5 6"],
#         ["A", "A B", "A B C", "A B C D", "A B C D E"],
#         ["10", "10 11", "10 11 12", "10 11 12 13", "10 11 12 13 14", "10 11 12 13 14 15"],
#         ["A B C D", "A B C", "A B", "A"],
#     ),
# )


# ------------------------------------------------------------------------------
# 19. Right-Aligned Triangle Patterns (day 8 & day 9)
# Given n = 5, return the 5 right-aligned patterns (with 2 spaces per indent):
#   a) ["        1", "      2 1", "    3 2 1", "  4 3 2 1", "5 4 3 2 1"]
#   b) ["        A", "      B B", "    C C C", "  D D D D", "E E E E E"]
#   c) ["        5", "      5 4", "    5 4 3", "  5 4 3 2", "5 4 3 2 1"]
#   d) ["        E", "      E D", "    E D C", "  E D C B", "E D C B A"]
#   e) ["        *", "      * *", "    * * *", "  * * * *", "* * * * *"]
# ------------------------------------------------------------------------------
# def print_day8_9_patterns(n: int = 5) -> tuple[list[str], list[str], list[str], list[str], list[str]]:
#     pass
#
# check(
#     "19. print_day8_9_patterns",
#     print_day8_9_patterns(5),
#     (
#         ["        1", "      2 1", "    3 2 1", "  4 3 2 1", "5 4 3 2 1"],
#         ["        A", "      B B", "    C C C", "  D D D D", "E E E E E"],
#         ["        5", "      5 4", "    5 4 3", "  5 4 3 2", "5 4 3 2 1"],
#         ["        E", "      E D", "    E D C", "  E D C B", "E D C B A"],
#         ["        *", "      * *", "    * * *", "  * * * *", "* * * * *"],
#     ),
# )


# ==============================================================================
# SECTION 3: ARRAYS & TWO POINTERS
# ==============================================================================

# ------------------------------------------------------------------------------
# 20. [DONE] Reverse List In-Place (itm_training/p02.py, python_basics/02)
# Reverse nums in-place (without .reverse() or slicing [::-1]).
# Example: [1, 2, 3, 4] -> [4, 3, 2, 1]
# ------------------------------------------------------------------------------
# def reverse_list(nums: list[int]) -> list[int]:
#     k = 1
#     for i in range(len(nums)//2):
#       nums[i],nums[len(nums)-k] = nums[len(nums)-k],nums[i]
#       k+=1
#     return nums


# check("20a. reverse_list", reverse_list([1, 2, 3, 4]), [4, 3, 2, 1])
# check("20b. reverse_list", reverse_list([10, 2, 4, 5, 2, 6, 9]), [9, 6, 2, 5, 4, 2, 10])


# ------------------------------------------------------------------------------
# 21. [DONE] Palindrome String (itm_training/p03.py, python_basics/02)
# Return True if string s is a palindrome (case-insensitive), else False.
# Example: "Madam" -> True, "madamm" -> False
# ------------------------------------------------------------------------------
# def is_palindrome_string(s: str) -> bool:
#     k=1
#     s=s.lower()
#     for i in range(len(s)//2):
#       if s[i]!=s[len(s)-k]:
#         return False
#       k+=1
#     return True

# check("21a. is_palindrome_string", is_palindrome_string("Madam"), True)
# check("21b. is_palindrome_string", is_palindrome_string("madamm"), False)


# ------------------------------------------------------------------------------
# 22. [DONE] Second Largest Distinct Element (itm_training/p07.py, q8.py, python_basics/02)
# Return the second largest distinct element, or -1 if it doesn't exist.
# Example: [4, 5, 5, 2] -> 4, [5, 5, 2] -> 2, [4] -> -1
# ------------------------------------------------------------------------------
# def second_largest_distinct(nums: list[int]) -> int:
#     large1=float('-inf')
#     large2=float('-inf')
#     for i in nums:
#       if i>large1:
#         large2=large1
#         large1=i
#       elif i>large2 and i<large1:
#         large2=i
#     if large2==float('-inf'):
#       return -1
#     else:
#       return int(large2)

# check("22a. second_largest_distinct", second_largest_distinct([4, 5, 5, 2]), 4)
# check("22b. second_largest_distinct", second_largest_distinct([5, 5, 2]), 2)
# check("22c. second_largest_distinct", second_largest_distinct([5, 5]), -1)


# ------------------------------------------------------------------------------
# 23. [DONE] Move Zeroes to End (itm_training/p08.py, q12.py)
# Move all 0s to the end in-place while keeping relative order of non-zeros.
# Example: [0, 1, 0, 3, 12] -> [1, 3, 12, 0, 0]
# ------------------------------------------------------------------------------
# def move_zeroes_to_end(nums: list[int]) -> list[int]:
#     start = 0
#     for i in range(len(nums)):
#       if nums[i]!=0:
#         nums[start],nums[i]=nums[i],nums[start]
#         start+=1
#     return nums

# check("23a. move_zeroes_to_end", move_zeroes_to_end([0, 1, 0, 3, 12]), [1, 3, 12, 0, 0])
# check("23b. move_zeroes_to_end", move_zeroes_to_end([0]), [0])


# ------------------------------------------------------------------------------
# 24. Move Zeroes to Front (itm_training/p08.1.py)
# Move all 0s to the front in-place while keeping relative order of non-zeros.
# Example: [1, 4, 2, 0, 5, 0] -> [0, 0, 1, 4, 2, 5]
# ------------------------------------------------------------------------------
# def move_zeroes_to_front(nums: list[int]) -> list[int]:
#     start = len(nums)-1
#     for i in range(len(nums)-1,-1,-1):
#         if nums[i]!=0:
#             nums[start],nums[i]=nums[i],nums[start]
#             start=start-1
#     return nums
# check("24. move_zeroes_to_front", move_zeroes_to_front([1, 4, 2, 0, 5, 0]), [0, 0, 1, 4, 2, 5])


# ------------------------------------------------------------------------------
# 25. [DONE] Segregate 0s and 1s (My Programs/two/t01.py)
# Given a binary array of 0s and 1s, place all 0s before all 1s in-place (O(N)).
# Example: [1, 0, 1, 0, 1, 0] -> [0, 0, 0, 1, 1, 1]
# ------------------------------------------------------------------------------
# def segregate_zeros_and_ones(nums: list[int]) -> list[int]:
    # coun0=0
    # coun1=0
    # for i in nums:
    #   if i == 0:
    #     coun0+=1
    #   else:
    #     coun1+=1
    # k=1
    # for i in range(coun0):
    #   if nums[i]==1:
    #     nums[i],nums[len(nums)-k]=nums[len(nums)-k],nums[i]
    #   k+=1
    # return nums
#------------------------------------------------------------------------
#     j = len(nums)-1
#     for i in range((len(nums)//2)):
#         if nums[i]== 1 and nums[j]==0:
#             nums[i],nums[j]=nums[j],nums[i]
#             i+=1
#             j-=1
#         elif i==1:
#             j-=1
#         elif j==0:
#             i+=1
#         else:
#             pass
#     return nums

# check("25a. segregate_zeros_and_ones", segregate_zeros_and_ones([1, 0, 1, 0, 1, 0]), [0, 0, 0, 1, 1, 1])
# check("25b. segregate_zeros_and_ones", segregate_zeros_and_ones([0, 0, 1]), [0, 0, 1])


# ------------------------------------------------------------------------------
# 26. [DONE] Two Sum in Sorted Array - Two Pointers (My Programs/two/t02.py)
# Given a sorted array and a target, return 0-based indices [i, j] of two
# elements that add up to target using O(1) extra space.
# Example: [2, 7, 11, 15, 27], target = 18 -> [1, 2]
# ------------------------------------------------------------------------------
# def two_sum_sorted(nums: list[int], target: int) -> list[int]:
#     seen = {}
#     for i in range(len(nums)):
#       partner = target - nums[i]
#       if partner in seen:
#         return [seen[partner],i]
#       else:
#         seen[nums[i]]=i
    # return -1
#------------------------------------------------------------------
#     j = len(nums)-1
#     i=0
#     l=[]
#     while i<=j:
#         if nums[i]+nums[j]>target:
#             j-=1
#         elif nums[i]+nums[j]<target:
#             i+=1
#         elif nums[i]+nums[j]==target:
#             l.append(i)
#             l.append(j)
#             return l

# check("26a. two_sum_sorted", two_sum_sorted([2, 7, 11, 15, 27], 18), [1, 2])
# check("26b. two_sum_sorted", two_sum_sorted([2, 7, 11, 15], 9), [0, 1])


# ------------------------------------------------------------------------------
# 27. K-th Missing Positive Number (itm_training/p06.py, p11.py)
# Given a sorted array of positive integers and k, return the k-th missing
# positive integer (including beyond the last element!).
# Example: [2, 3, 4, 7, 11], k = 5 -> 9 (missing: 1, 5, 6, 8, 9...)
# ------------------------------------------------------------------------------
# def kth_missing_positive(arr: list[int], k: int) -> int:
#     nums = set(arr)
#     target = 1
#     for i in range(1,len(arr)+k+1):
#         if i not in nums:
#             if target==k:
#                 return i
#             target+=1
# check("27a. kth_missing_positive", kth_missing_positive([2, 3, 4, 7, 11], 5), 9)
# check("27b. kth_missing_positive", kth_missing_positive([1, 2, 3, 4], 2), 6)


# ------------------------------------------------------------------------------
# 28. Missing Number 0..n (itm_training/q16.py)
# Given n distinct numbers in range [0, n], return the one missing number.
# Aim for O(N) time and O(1) space (Sum formula or XOR).
# Example: [3, 0, 1] -> 2
# ------------------------------------------------------------------------------
# def missing_number(nums: list[int]) -> int:
#     pass
#
# check("28a. missing_number", missing_number([3, 0, 1]), 2)
# check("28b. missing_number", missing_number([0, 1]), 2)


# ------------------------------------------------------------------------------
# 29. Single Number - Bitwise XOR (itm_training/q14.py)
# Every element appears twice except one. Find that single one in O(N) time, O(1) space.
# Example: [4, 1, 2, 1, 2] -> 4
# ------------------------------------------------------------------------------
# def single_number(nums: list[int]) -> int:
#     pass
#
# check("29a. single_number", single_number([4, 1, 2, 1, 2]), 4)
# check("29b. single_number", single_number([2, 2, 1]), 1)


# ==============================================================================
# SECTION 4: HASHING & MAPS (hashes/, itm_training/, dsa_mastery/)
# ==============================================================================

# ------------------------------------------------------------------------------
# 30. Frequency Counter & Max Frequency (hashes/h1.py, itm_training/hashing/h01.py)
# Return a dict of {element: count} for all elements in nums.
# Example: [1, 2, 1, 3, 2, 1] -> {1: 3, 2: 2, 3: 1}
# ------------------------------------------------------------------------------
# def frequency_map(nums: list[int]) -> dict[int, int]:
#     seen = {}
#     for i in nums:
#         seen[i]=seen.get(i,0)+1
#     return seen
        
# check("30. frequency_map", frequency_map([1, 2, 1, 3, 2, 1]), {1: 3, 2: 2, 3: 1})


# ------------------------------------------------------------------------------
# 31. First Non-Repeating Element in Array (hashes/h2.py)
# Return the first element with frequency 1, or -1 if none exists.
# Example: [4, 5, 1, 2, 0, 4] -> 5
# ------------------------------------------------------------------------------
# def first_non_repeating_num(nums: list[int]) -> int:
#     seen={}
#     for i in nums:
#         seen[i]=seen.get(i,0)+1
#     for j in seen:
#         if seen[j]==1:
#             return j
#     return -1

# check("31a. first_non_repeating_num", first_non_repeating_num([4, 5, 1, 2, 0, 4]), 5)
# check("31b. first_non_repeating_num", first_non_repeating_num([1, 1, 2, 2]), -1)


# ------------------------------------------------------------------------------
# 32. First Non-Repeating Character in String (hashes/h8.py)
# Return the first character with frequency 1, or "$" if none exists.
# Example: "geeksforgeeks" -> "f"
# ------------------------------------------------------------------------------
# def first_non_repeating_char(s: str) -> str:
#     seen={}
#     for i in range(len(s)):
#         seen[s[i]]=seen.get(s[i],0)+1
#     for j in seen:
#         if seen[j]==1:
#             return j
#     return '$'

# check("32a. first_non_repeating_char", first_non_repeating_char("geeksforgeeks"), "f")
# check("32b. first_non_repeating_char", first_non_repeating_char("aabb"), "$")


# ------------------------------------------------------------------------------
# 33. Contains Duplicate (hashes/h3.py, itm_training/q11.py)
# Return True if any value appears at least twice in nums, else False (O(N)).
# Example: [3, 7, 1, 7] -> True
# ------------------------------------------------------------------------------
# def contains_duplicate(nums: list[int]) -> bool:
#     seen = {}
#     for i in nums:
#         seen[i]=seen.get(i,0)+1
#     for j in seen:
#         if seen[j]>1:
#             return True
#     return False
# check("33a. contains_duplicate", contains_duplicate([3, 7, 1, 7]), True)
# check("33b. contains_duplicate", contains_duplicate([1, 2, 3]), False)


# ------------------------------------------------------------------------------
# 34. Intersection of Two Arrays (hashes/h4.py)
# Return a list of unique elements present in both a and b.
# Example: [1, 2, 2, 1], [2, 2] -> [2]
# ------------------------------------------------------------------------------
# def array_intersection(a: list[int], b: list[int]) -> list[int]:
    # seen={}
    # ans=[]
    # for i in a:
    #     seen[i]=seen.get(i,0)+1
    # for j in b:
    #     if j in seen:
    #         ans.append(j)
    # return list(set(ans))
#-----------------------------------------------------------
    # seen = set(b)
    # ans=[]
    # for i in a:
    #     if i in seen:
    #         ans.append(i)
    #         seen.remove(i)
    # return ans

# r34a = array_intersection([1, 2, 2, 1], [2, 2])
# r34b = array_intersection([4, 9, 5], [9, 4, 9, 8, 4])
# check("34a. array_intersection", sorted(r34a) if r34a is not None else None, [2])
# check("34b. array_intersection", sorted(r34b) if r34b is not None else None, [4, 9])


# ------------------------------------------------------------------------------
# 35. Two Sum - Hash Map (itm_training/p01.py, hashes/h6.py, h7.py)
# Return 0-based indices [i, j] of two numbers adding to target in O(N) time.
# Example: [5, 2, 8, 3], target = 11 -> [2, 3]
# ------------------------------------------------------------------------------
# def two_sum(nums: list[int], target: int) -> list[int]:
#     seen = {}
#     l=[]
#     for i in range(len(nums)):
#         partner = target - nums[i]
#         if partner in seen:
#             l.append(seen[partner])
#             l.append(i)
#             return l
#         else:
#             seen[nums[i]]=i
#     return -1

# check("35a. two_sum", two_sum([5, 2, 8, 3], 11), [2, 3])
# check("35b. two_sum", two_sum([10, 3, 5, 9, 2], 8), [1, 2])


# ------------------------------------------------------------------------------
# 36. Elements Appearing More Than n/k Times (hashes/h9.py)
# Return a list of all elements whose count > len(arr) // k.
# Example: [3, 1, 2, 2, 1, 2, 3, 3], k = 4 -> [2, 3] (count > 2)
# ------------------------------------------------------------------------------
# def elements_more_than_n_by_k(arr: list[int], k: int) -> list[int]:
#     seen = {}
#     ans=[]
#     for i in arr:
#         seen[i]=seen.get(i,0)+1
#     for j in seen:
#         if seen[j]>(len(arr)//k):
#             ans.append(j)
#     return ans

# r36 = elements_more_than_n_by_k([3, 1, 2, 2, 1, 2, 3, 3], 4)
# check("36. elements_more_than_n_by_k", sorted(r36) if r36 is not None else None, [2, 3])


# ------------------------------------------------------------------------------
# 37. Spy Detected! - Unique Element 1-Based Index (itm_training/q15.py)
# All elements in a are identical except one. Return its 1-based index in O(N).
# Example: [11, 13, 11, 11] -> 2
# ------------------------------------------------------------------------------
# def spy_detected(a: list[int]) -> int:
#     seen={}
#     for i in a:
#         seen[i]=seen.get(i,0)+1
#     for j in seen:
#         if seen[j]==1:
#             k=j
#             break
#     for l in range(len(a)):
#         if a[l]==k:
#             return l+1

# check("37a. spy_detected", spy_detected([11, 13, 11, 11]), 2)
# check("37b. spy_detected", spy_detected([2, 2, 2, 9]), 4)


# ------------------------------------------------------------------------------
# 38. Valid Anagram (dsa_mastery/01_arrays_hashing/p01_valid_anagram.py)
# Return True if t is an anagram of s in O(N) time (try the 1-dict approach!).
# Example: "anagram", "nagaram" -> True
# ------------------------------------------------------------------------------
# def is_anagram(s: str, t: str) -> bool:
#     seen = {}
#     if len(s)!=len(t):
#         return False
#     else:
#         for i in range(len(s)):
#             seen[s[i]]=seen.get(s[i],0)+1
#         for j in range(len(t)):
#             if t[j] in seen:
#                 seen[t[j]] = seen.get(t[j])-1
#         for k in seen:
#             if seen[k]!=0:
#                 return False
#         return True

# check("38a. is_anagram", is_anagram("anagram", "nagaram"), True)
# check("38b. is_anagram", is_anagram("rat", "car"), False)
# check("38c. is_anagram", is_anagram("a", "ab"), False)


# ------------------------------------------------------------------------------
# 39. Group Anagrams (dsa_mastery/01_arrays_hashing/p03_group_anagrams.py)
# Group words that are anagrams of each other.
# Example: ["eat", "tea", "tan", "ate", "nat", "bat"]
# ------------------------------------------------------------------------------
# def group_anagrams(strs: list[str]) -> list[list[str]]:
#     seen = {}
#     ans=[]
#     for i in strs:
#         sorts = "".join(sorted(i))
#         if sorts not in seen:
#             seen[sorts]=[i]
#         else:
#             seen[sorts].append(i)
#     for j in seen:
#         ans.append(seen[j])
#     return ans

# res_ga = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
# check(
#     "39. group_anagrams",
#     sorted([sorted(g) for g in res_ga]) if res_ga is not None else None,
#     [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]],
# )


# ------------------------------------------------------------------------------
# 40. Subarray Sum Equals K (dsa_mastery/01_arrays_hashing/p02_subarray_sum_k.py)
# Return total number of contiguous subarrays whose sum equals k (Prefix Sum + Dict).
# Example: [1, -1, 0], k = 0 -> 3
# ------------------------------------------------------------------------------
# def subarray_sum_k(nums: list[int], k: int) -> int:
#     pass
#
# check("40a. subarray_sum_k", subarray_sum_k([1, 1, 1], 2), 2)
# check("40b. subarray_sum_k", subarray_sum_k([1, 2, 3], 3), 2)
# check("40c. subarray_sum_k", subarray_sum_k([1, -1, 0], 0), 3)


# ==============================================================================
# SECTION 5: BINARY SEARCH (My Programs/binary serach/, itm_training/)
# ==============================================================================

# ------------------------------------------------------------------------------
# 41. Standard Binary Search (b1.py, p09.py)
# Return index of target in sorted array nums, or -1 if not found (O(log N)).
# Example: [2, 5, 8, 12, 16, 23], target = 16 -> 4
# ------------------------------------------------------------------------------
# def binary_search(nums: list[int], target: int) -> int:
#     pass
#
# check("41a. binary_search", binary_search([2, 5, 8, 12, 16, 23], 16), 4)
# check("41b. binary_search", binary_search([2, 5, 8, 12, 16, 23], 99), -1)


# ------------------------------------------------------------------------------
# 42. First Occurrence in Sorted Array (b3.py)
# Return the FIRST index of target in a sorted array with duplicates, or -1.
# Watch out: move `end = mid - 1` (NOT `end = end - 1`!).
# Example: [2, 4, 6, 6, 6, 7], target = 6 -> 2
# ------------------------------------------------------------------------------
# def first_occurrence(nums: list[int], target: int) -> int:
#     pass
#
# check("42a. first_occurrence", first_occurrence([2, 4, 6, 6, 6, 7], 6), 2)
# check("42b. first_occurrence", first_occurrence([2, 4, 6], 5), -1)


# ------------------------------------------------------------------------------
# 43. Last Occurrence in Sorted Array (b4.py, b5.py)
# Return the LAST index of target in a sorted array with duplicates, or -1.
# Example: [2, 4, 6, 6, 6, 7], target = 6 -> 4
# ------------------------------------------------------------------------------
# def last_occurrence(nums: list[int], target: int) -> int:
#     pass
#
# check("43a. last_occurrence", last_occurrence([2, 4, 6, 6, 6, 7], 6), 4)
# check("43b. last_occurrence", last_occurrence([2, 4, 6], 5), -1)


# ------------------------------------------------------------------------------
# 44. Count Occurrences in Sorted Array (b6.py)
# Count how many times target appears in a sorted array in O(log N) time.
# Hint: last - first + 1 (if found, else 0).
# Example: [2, 4, 6, 6, 6, 7, 7, 7], target = 7 -> 3
# ------------------------------------------------------------------------------
# def count_occurrences(nums: list[int], target: int) -> int:
#     pass
#
# check("44a. count_occurrences", count_occurrences([2, 4, 6, 6, 6, 7, 7, 7], 7), 3)
# check("44b. count_occurrences", count_occurrences([2, 4, 6], 9), 0)


# ------------------------------------------------------------------------------
# 45. Search in Rotated Sorted Array (b2.py)
# Search target in a rotated sorted array with distinct elements in O(log N).
# Example: [6, 7, 8, 9, 10, 3, 4, 5], target = 3 -> 5
# ------------------------------------------------------------------------------
# def search_rotated(nums: list[int], target: int) -> int:
#     pass
#
# check("45a. search_rotated", search_rotated([6, 7, 8, 9, 10, 3, 4, 5], 3), 5)
# check("45b. search_rotated", search_rotated([6, 7, 8, 9, 10, 3, 4, 5], 8), 2)
# check("45c. search_rotated", search_rotated([6, 7, 8, 9, 10, 3, 4, 5], 99), -1)


# ------------------------------------------------------------------------------
# 46. Peak Index in a Mountain Array (itm_training/p10.py)
# Return index of the peak element in a mountain array in O(log N) time.
# Example: [2, 4, 6, 8, 10, 8, 5] -> 4
# ------------------------------------------------------------------------------
# def peak_index_in_mountain_array(arr: list[int]) -> int:
#     pass
#
# check("46a. peak_index_in_mountain_array", peak_index_in_mountain_array([2, 4, 6, 8, 10, 8, 5]), 4)
# check("46b. peak_index_in_mountain_array", peak_index_in_mountain_array([0, 10, 5, 2]), 1)


# ------------------------------------------------------------------------------
# 47. Integer Square Root via Binary Search (b7.py)
# Return floor(sqrt(target)) in O(log N) time without using math.sqrt or **.
# Example: 8 -> 2, 16 -> 4
# ------------------------------------------------------------------------------
# def my_sqrt(target: int) -> int:
#     pass
#
# check("47a. my_sqrt", my_sqrt(8), 2)
# check("47b. my_sqrt", my_sqrt(16), 4)
# check("47c. my_sqrt", my_sqrt(0), 0)


# ------------------------------------------------------------------------------
# 48. Search Element Whose Square Equals Target (b8.py)
# Return the element in sorted array nums whose square == target, or -1.
# Example: [2, 4, 6, 7, 8, 9], target = 49 -> 7
# ------------------------------------------------------------------------------
# def search_square_match(nums: list[int], target: int) -> int:
#     pass
#
# check("48a. search_square_match", search_square_match([2, 4, 6, 7, 8, 9], 49), 7)
# check("48b. search_square_match", search_square_match([2, 4, 6, 7, 8, 9], 50), -1)


# ==============================================================================
# SECTION 6: SORTING, GREEDY & CODEFORCES WARM-UPS
# ==============================================================================

# ------------------------------------------------------------------------------
# 49. Selection Sort (sorting/selection.py, itm_training/q9.py)
# Sort and return nums using Selection Sort (O(N^2)).
# Example: [3, 5, 6, 7, 2, 11] -> [2, 3, 5, 6, 7, 11]
# ------------------------------------------------------------------------------
# def selection_sort(nums: list[int]) -> list[int]:
#     pass
#
# check("49. selection_sort", selection_sort([3, 5, 6, 7, 2, 11]), [2, 3, 5, 6, 7, 11])


# ------------------------------------------------------------------------------
# 50. Insertion Sort (sorting/insertion.py)
# Sort and return nums using Insertion Sort (O(N^2)).
# Example: [5, 2, 4, 6, 1, 3] -> [1, 2, 3, 4, 5, 6]
# ------------------------------------------------------------------------------
# def insertion_sort(nums: list[int]) -> list[int]:
#     pass
#
# check("50. insertion_sort", insertion_sort([5, 2, 4, 6, 1, 3]), [1, 2, 3, 4, 5, 6])


# ------------------------------------------------------------------------------
# 51. Assign Cookies / Greedy Matching (My Programs/greed/g1.py)
# Given children's greed factors g and cookie sizes s, return max content children
# (each cookie s[j] can satisfy at most ONE child with s[j] >= g[i]).
# Hint: Sort both arrays and use two pointers!
# Example: g = [1, 2, 3], s = [1, 1] -> 1
# ------------------------------------------------------------------------------
# def find_content_children(g: list[int], s: list[int]) -> int:
#     pass
#
# check("51a. find_content_children", find_content_children([1, 2, 3], [1, 1]), 1)
# check("51b. find_content_children", find_content_children([1, 2], [1, 2, 3]), 2)


# ------------------------------------------------------------------------------
# 52. Twins - Codeforces 160A (itm_training/q10.py, q13.py)
# Return the minimum number of coins to take so their sum is strictly > the rest.
# Tip: Watch out for single-coin arrays like [5] (loop range edge case!).
# Example: [3, 3] -> 2, [2, 1, 2] -> 2, [5] -> 1
# ------------------------------------------------------------------------------
# def min_coins_twins(coins: list[int]) -> int:
#     pass
#
# check("52a. min_coins_twins", min_coins_twins([3, 3]), 2)
# check("52b. min_coins_twins", min_coins_twins([2, 1, 2]), 2)
# check("52c. min_coins_twins", min_coins_twins([5]), 1)


# ------------------------------------------------------------------------------
# 53. Football Points & Watermelon - Codeforces (itm_training/p04.py, p05.py)
# a) football_points(wins, draws, losses) -> wins*3 + draws
# b) can_split_watermelon(w) -> "YES" if w > 2 and w % 2 == 0 else "NO"
# ------------------------------------------------------------------------------
# def football_points(wins: int, draws: int, losses: int) -> int:
#     pass
#
# def can_split_watermelon(w: int) -> str:
#     pass
#
# check("53a. football_points", football_points(3, 1, 2), 10)
# check("53b. can_split_watermelon", can_split_watermelon(8), "YES")
# check("53c. can_split_watermelon", can_split_watermelon(2), "NO")


if __name__ == "__main__":
    # print("Blueprint ready! Uncomment any problem block (Ctrl + /) and press Run.")
    pass
