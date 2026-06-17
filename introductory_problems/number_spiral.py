import sys

tokens = sys.stdin.readlines()

n = int(tokens[0])

for i in range(1, n + 1, 1):
    [x, y] = [int(x) for x in tokens[i].split()]
    if x > y:
        diagonal = x * x - x + 1
        if x % 2 == 0:
            print(diagonal + x - y)
        else:
            print(diagonal - x + y)
    else:
        diagonal = y * y - y + 1
        if y % 2 == 0:
            print(diagonal - y + x)
        else:
            print(diagonal + y - x)
