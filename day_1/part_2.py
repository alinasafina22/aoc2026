from collections import Counter
with open("/Users/alinasafina/PycharmProjects/aoc2026/day_1/input.txt") as f:
    lines = f.read().strip().split("\n")

counter = Counter(lines)
most_common = counter.most_common()
result = 1
for k, v in most_common[-3:]:
    result = result * int(k)

print(result)