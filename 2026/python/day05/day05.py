from functools import lru_cache
from itertools import product
from collections import deque

test_input = "[bksp] [9] [2] [*5] [oct] [1->9] [0->3] [*9] [/2]"

lru_cache(maxsize=None)
def press(input, button):
    if button == "[9]":
        if input == "0":
            return "9"
        return input + "9"
    if button == "[2]":
        if input == "0":
            return "2"
        return str(input) + "2"
    if button == "[*9]":
        return str(int(input) * 9)
    if button == "[*5]":
        return str(int(input) * 5)
    if button == "[/2]":
        return str(int(input) // 2)
    if button == "[0->3]":
        return input.replace("0", "3")
    if button == "[1->9]":
        return input.replace("1", "9")
    if button == "[oct]":
        return oct(int(input))[2:]
    if button == "[bksp]":
        if len(input) == 1:
            return "0"
        return input[:-1]


unique_digits = set()
buttons = test_input.split(" ")
for i in range(1, 4):
    for button_combo in product(buttons, repeat=i):
        input = "0"
        for button in button_combo:
            print(button_combo)
            input = press(input, button)
        unique_digits.add(input)

results, next = {0}, deque(["0"])


while next:
    start = next.popleft()
    for button in buttons:
        moved_to = press(start, button)
        if moved_to not in results and int(moved_to) < 10000:
            results.add(moved_to)
            next.append(moved_to)
        else:
            continue

print(sum(map(int, results)))