from collections import Counter
way = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv" * 700

with open("/Users/alinasafina/PycharmProjects/aoc2026/day_2/input.txt") as f:
    instructions = f.read()

c = Counter(instructions)
result = 0
i = 0
while sum(c.values()) > 0:
    for j in range(6, 0, -1):
        pointer = way[i+j]
        if c[pointer]:
            c[pointer] -= 1
            i += j
            result += j
            break

print(result)