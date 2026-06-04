import sys

tokens = sys.stdin.read().split("\n")

n = int(tokens[0])
nums = [int(x) for x in tokens[1].split()]
sum = 0
expected = int(n * (n + 1) / 2)
for i in nums:
    sum += i

print(expected - sum)
