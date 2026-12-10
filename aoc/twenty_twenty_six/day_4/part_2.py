from pathlib import Path
from aoc.helpers.input import Input
from math import inf


COLORS = ['r', 'o', 'y', 'g', 'b', 'v']


def calculate_shortest_sequence(barcode):
    barcode = list(barcode)
    for length in range(1, len(barcode) + 1):
        sequence = list(barcode[:length]) # o??v???y
        j = length

        while j < len(barcode):
            k = j % length

            if barcode[j] != "?":
                if sequence[k] == "?":
                    sequence[k] = barcode[j]
                elif sequence[k] != barcode[j]:
                    break
            j += 1

        if j == len(barcode):
            return length


def solve(input: list[str]):
    total = 0
    barcode = "".join(input)
    distance = calculate_shortest_sequence(barcode)
    total += distance
    return total


def tests():
    input = [
        "rro??",
        "?g",
        "?g???",
        "??r?????",
        "??g?",
        "??",
        "yy?v?o",
        "???v",
        "b?g??",
        "?y??v?or",
        "????r?o",
        "??",
        "?????",
        "?r??v?r",
    ]
    res = solve(input)
    print(res)


def solution():
    input = Input(Path(__file__).resolve().parent).extract_by_newline()
    res = solve(input)
    print(res)


def driver():
    tests()
    solution()
