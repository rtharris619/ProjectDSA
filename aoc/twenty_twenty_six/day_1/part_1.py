from pathlib import Path
from aoc.helpers.input import Input
from collections import Counter


def solve(input: list[str]):
    items = Counter(input)
    most_common = items.most_common(3)
    total = 1
    for item in most_common:
        k, _ = item
        total *= int(k)
    return total


def tests():
    input: list[str] = [
        "57",
        "57",
        "55",
        "57",
        "76",
        "78",
        "57",
        "45",
        "43",
        "78",
        "43",
        "76",
        "43",
        "78",
        "57",
        "45",
        "57",
        "76",
        "43",
        "43",
        "76",
    ]
    res = solve(input)
    print(res)


def solution():
    input = Input(Path(__file__).resolve().parent).extract_by_newline()
    res = solve(input)
    print(res)


def driver():
    # tests()
    solution()