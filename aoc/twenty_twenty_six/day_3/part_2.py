from pathlib import Path
from aoc.helpers.input import Input


TREE = "#"
GROUND = "."


def count_squares(row: int, col: int, forest: list[str]):
    pass


def solve(forest: list[str]):
    squares = 0
    for row in range(len(forest)):
        for col in range(len(forest[0])):
            if forest[row][col] == TREE:
                squares += count_squares(row, col, forest)
    return squares


def tests():
    input = [
        "#...#",
        ".....",
        ".....",
        ".....",
        "#...#",
    ]
    res = solve(input)
    print(res) # 1

    input = [
        ".#...",
        "....#",
        ".....",
        "#....",
        "...#.",
    ]
    res = solve(input)
    print(res) # 1


def solution():
    input = Input(Path(__file__).resolve().parent).extract_by_newline()
    res = solve(input)
    print(res)


def driver():
    tests()
    # solution()
