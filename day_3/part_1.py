with open("/Users/alinasafina/PycharmProjects/aoc2026/day_3/input.txt") as f:
    lines = f.readlines()
    lines = [line.strip() for line in lines]

counter = 0

for index_line, line in enumerate(lines):
    trees = []
    for index, char in enumerate(line):
        if char == "#":
            print(trees)
            if len(trees) > 0:
                for previous_tree in trees:
                    next_row = (index - previous_tree) + index_line
                    print(next_row)
                    if next_row > len(lines)-1:
                        continue
                    if lines[next_row][previous_tree] == "#" and lines[next_row][index] == "#":
                        counter += 1
            trees.append(index)
print(counter)



