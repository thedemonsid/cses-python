import sys

n = int(sys.stdin.read())

if n == 1:
    print(1)
elif n < 4:
    print("NO SOLUTION")
else:
    ans: list[int] = []
    for i in range(n - int(n % 2 == 0), 0, -2):
        ans.append(i)
    for i in range(n - int(n % 2 != 0), 0, -2):
        ans.append(i)
    print(*ans)
