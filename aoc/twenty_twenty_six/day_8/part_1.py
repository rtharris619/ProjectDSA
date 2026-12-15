from pathlib import Path
from aoc.helpers.input import Input


def solve(input: list[str]):
    seed_line = input[0].split()
    password_start_line = input[1].split()
    password_length_line = input[2].split()

    seed = list(seed_line[-1])
    start = int(password_start_line[-1])
    length = int(password_length_line[-1])

    arr = seed.copy()
    left = 0
    right = 0
    while len(arr) < start + length:
        right = left * 2 + 1
        to_append = arr[left:right]
        to_append.reverse()
        arr.extend(to_append)
        left += 1

    return "".join(arr[start-1:start-1+length])


def tests():
    input = [
        "Seed: abcde",
        "Password start: 60",
        "Password length: 8",
    ]
    res = solve(input)
    print(res)


def solution():
    input = Input(Path(__file__).resolve().parent).extract_by_newline()
    res = solve(input)
    print(res)


def driver():
    tests() # dceacbed
    solution() # wdkcfnrkwdfnrjcr
