with open("/Users/alinasafina/PycharmProjects/aoc2026/day_4/input.txt") as f:
    lines = [line.strip() for line in f]

result = 0

giant_barcode = ""

for line in lines:
    giant_barcode += line.strip()

lines = [giant_barcode]

for line in lines:
    for k in range(1, len(line) + 1):
        fits = True

        for i in range(k):
            known = set()

            for pos in range(i, len(line), k):
                if line[pos] != "?":
                    known.add(line[pos])

            if len(known) > 1:
                fits = False
                break

        if fits:
            result += k
            break

print(result)