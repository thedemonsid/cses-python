import sys

seq = list(sys.stdin.read())
left = 0
right = 0
count: int = 0
max_count: int = 0
while right < seq.__len__():
    if seq[right] == seq[left]:
        count += 1
        right += 1
    else:
        max_count = max(count, max_count)
        left = right
        count = 0

max_count = max(count, max_count)
print(max_count)
