# #football Problem solved Codeforces
# import sys
# input = sys.stdin.readline
# score , draw, no = map(int,input().split())
# scoring = score*3+draw
# print(scoring)

nums = [3,4,5,6,7,7]
suffix=[]
total = 0
for i in range(len(nums) - 1, -1, -1):
    total += nums[i]
    suffix.append(total)
suffix.reverse()
print(suffix)