with open("/Users/alinasafina/repos/aoc2026/day_5/input.txt") as f:
    buttons = [button[1:-1] for button in f.read().split()]

def press(value, button):
    if button == "bksp":
        return value // 10

    if button == "oct":
        return int(oct(value)[2:]) if value else 0

    if button.startswith("*"):
        return value * int(button[1:])

    if button.startswith("/"):
        return value // int(button[1:])

    if "->" in button:
        a, b = button.split("->")
        return int(str(value).replace(a, b))

    return int(str(value) + button) if value else int(button)


reachable = {0}
current = {0}

for _ in range(3):
    next_values = set()

    for value in current:
        for button in buttons:
            next_values.add(press(value, button))

    reachable.update(next_values)
    current = next_values

result = sum(reachable)
print(result)