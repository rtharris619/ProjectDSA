from pathlib import Path
from aoc.helpers.input import Input
from collections import Counter


def sort_key(item):
    key, count = item

    if key == "r":
        return 0
    elif key == "v":
        return 1
    elif key == "b":
        return 2
    elif key == "g":
        return 3
    elif key == "y":
        return 4
    elif key == "o":
        return 5


def solve(program: str):
    total_distance = 0

    distances = {
        ('r', 'v'): 5, ('r', 'b'): 4, ('r', 'g'): 3, ('r', 'y'): 2, ('r', 'o'): 1,
        ('v', 'b'): 5, ('v', 'g'): 4, ('v', 'y'): 3, ('v', 'o'): 2,
        ('b', 'g'): 5, ('b', 'y'): 4, ('b', 'o'): 3,
        ('g', 'y'): 5, ('g', 'o'): 4,
        ('y', 'o'): 5
        }

    program_counter = Counter(program)
    program_counter_sorted = dict(sorted(program_counter.items(), key=sort_key))

    prev_color = None
    for key, val in program_counter_sorted.items():
        if key == "r":
            total_distance += (val * 6)
        else:
            if val >= 2:
                total_distance += ((val - 1) * 6)
            # transition bit
            total_distance += distances[(prev_color, key)]

        prev_color = key
    
    return total_distance


def tests():
    input = "rvbyo"
    res = solve(input)
    print(res)

    # input = "vrvbvg"
    # res = solve(input)
    # print(res)

    # input = "groovyyoyo"
    # res = solve(input)
    # print(res)

    # input = "roygbvroygbvroygbv"
    # res = solve(input)
    # print(res)


def solution():
    input = Input(Path(__file__).resolve().parent).extract()
    res = solve(input)
    print(res)


def driver():
    tests()
    # solution()
