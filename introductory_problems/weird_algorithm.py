import sys

number = int(sys.stdin.read())
output: list[int] = []
while number != 1:
    output.append(number)
    if number % 2 != 0:
        number = number * 3 + 1
    else:
        number = int(number / 2)
output.append(1)
print(*output)
