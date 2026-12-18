with open("/Users/alinasafina/repos/aoc2026/day_5/input.txt") as f:
    buttons = [button[1:-1] for button in f.read().split()]


def press(value, button):
    if button == "bksp":
        result = value // 10

    elif button == "oct":
        result = int(oct(value)[2:]) if value else 0

    elif button.startswith("*"):
        result = value * int(button[1:])

    elif button.startswith("/"):
        result = value // int(button[1:])

    elif "->" in button:
        a, b = button.split("->")
        result = int(str(value).replace(a, b))

    else:
        result = int(str(value) + button) if value else int(button)

    if result > 9999:
        return value

    return result


reachable = {0}
current = [0]

while current:
    next_values = []

    for value in current:
        for button in buttons:
            new_value = press(value, button)

            if new_value not in reachable:
                reachable.add(new_value)
                next_values.append(new_value)

    current = next_values

result = sum(reachable)
print(result)