with open("/Users/alinasafina/PycharmProjects/aoc2026/day_3/input.txt") as f:
    lines = [line.strip() for line in f]

trees = {
    (row, col)
    for row, line in enumerate(lines)
    for col, char in enumerate(line)
    if char == "#"
}

found = set()

for r1, c1 in trees:
    for r2, c2 in trees:
        if (r1, c1) == (r2, c2):
            continue

        dr = r2 - r1
        dc = c2 - c1

        for pdr, pdc in ((dc, -dr), (-dc, dr)):
            corner3 = (r2 + pdr, c2 + pdc)
            corner4 = (r1 + pdr, c1 + pdc)

            if corner3 in trees and corner4 in trees:
                square = frozenset({
                    (r1, c1),
                    (r2, c2),
                    corner3,
                    corner4,
                })
                found.add(square)

print(len(found))