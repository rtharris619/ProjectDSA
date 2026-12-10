from pathlib import Path
from aoc.helpers.input import Input
from collections import deque
import sys
sys.setrecursionlimit(20000) # default is 1000 stack frames


def solve(input: str):
    buttons = []
    for button in input.split(" "):
        i = button.index("[")
        j = button.index("]")
        buttons.append(button[i+1:j])
    # numbers = get_reachable_numbers(buttons, 0, set())
    numbers = get_reachable_numbers_bfs(buttons)
    return sum(numbers)


def apply_button(current: int, button: str) -> int:
    if button.startswith("*"):
        return current * int(button[1:])

    if button.startswith("/"):
        return current // int(button[1:])

    if "->" in button:
        start, end = button.split("->")
        return int(str(current).replace(start, end))

    if button == "oct":
        return int(format(current, "o"))

    if button == "bksp":
        return current // 10

    return int(str(current) + button)


def get_reachable_numbers(
    buttons: list[str],
    current: int,
    combos: set[int]
) -> set:
    if current in combos:
        return combos

    combos.add(current)

    for button in buttons:
        number = apply_button(current, button)
        if number <= 9999:
            get_reachable_numbers(buttons, number, combos)

    return combos


def get_reachable_numbers_bfs(buttons: list[str]):
    visited = {0}
    queue = deque([0])
    while queue:
        current = queue.popleft()
        for button in buttons:
            number = apply_button(current, button)
            if number <= 9999 and number not in visited:
                visited.add(number)
                queue.append(number)
    return visited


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
    solution() # 41386628
