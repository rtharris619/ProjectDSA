from pathlib import Path
from aoc.helpers.input import Input


def solve(input: str):
    buttons = []
    for button in input.split(" "):
        i = button.index("[")
        j = button.index("]")
        buttons.append(button[i+1:j])
    numbers = get_reachable_numbers(buttons, 0, 0, set())
    return sum(numbers)


def get_reachable_numbers(buttons: list[str], current: int, counter: int, combos: set):
    if counter == 3:
        return combos

    for button in buttons:
        if button.startswith("*"):
            multiplier = int(button[1:])
            number = str(current * multiplier)
        elif button.startswith("/"):
            divisor = int(button[1:])
            number = str(current // divisor)
        elif "->" in button:
            start = button[0:button.index("-")]
            end = button[button.index(">")+1:]
            current_str = str(current)
            number = current_str.replace(start, end)
        elif button == "oct":
            number = format(current, "o")
        elif button == "bksp":
            current_str = str(current)
            if len(current_str) > 1:
                current_str = current_str[:-1]
                number = current_str
            else:
                number = "0"
        else:
            number = str(current) + button
        combos.add(int(number))
        get_reachable_numbers(buttons, int(number), counter + 1, combos)
    return combos


def tests():
    input = "[9] [*9] [/2] [1->9] [oct] [bksp]"
    res = solve(input)
    print(res)


def solution():
    input = Input(Path(__file__).resolve().parent).extract()
    res = solve(input)
    print(res)


def driver():
    # tests()
    solution()
