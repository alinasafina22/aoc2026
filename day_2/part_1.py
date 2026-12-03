way = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv" * 100

with open("/Users/alinasafina/PycharmProjects/aoc2026/day_2/input.txt") as f:
    instructions = f.read()

result = 0
pointer = 1
for instruction in instructions:
    counter = 0
    while instruction != way[pointer]:
        counter += 1
        pointer += 1
    pointer += 1
    result += counter + 1

print(result)

