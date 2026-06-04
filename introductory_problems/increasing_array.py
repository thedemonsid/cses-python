import sys

tokens = sys.stdin.read().split("\n")

n = int(tokens[0])
nums = [int(x) for x in tokens[1].split()]
ans = 0
for i in range(n - 1):
    if nums[i] > nums[i + 1]:
        ans += nums[i] - nums[i + 1]
        nums[i + 1] = nums[i]
print(ans)
