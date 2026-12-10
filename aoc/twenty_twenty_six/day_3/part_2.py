from pathlib import Path
from aoc.helpers.input import Input
from itertools import permutations


TREE = "#"
GROUND = "."


def get_tree_set(forest: list[str]):
    trees = set()
    for row in range(len(forest)):
        for col in range(len(forest[0])):
            if forest[row][col] == TREE:
                trees.add((col, row))
    return trees


def get_squares(trees: set):
    squares = 0
    for a in trees:
        for b in trees:
            if a == b:
                continue
            dx = b[0] - a[0]
            dy = b[1] - a[1]
            rx = -dy
            ry = dx

            c = (b[0] + rx, b[1] + ry)
            d = (a[0] + rx, a[1] + ry)

            if c in trees and d in trees:
                squares += 1
    return squares // 4


def get_squares_permutations(trees: set):
    squares = 0
    for a, b in permutations(trees, 2):
        dx = b[0] - a[0]
        dy = b[1] - a[1]
        rx = -dy
        ry = dx

        c = (b[0] + rx, b[1] + ry)
        d = (a[0] + rx, a[1] + ry)

        if c in trees and d in trees:
            squares += 1

    return squares // 4


def solve(forest: list[str]):
    trees = get_tree_set(forest)
    return get_squares(trees)
    


def tests():
    # input = [
    #     "#...#",
    #     ".....",
    #     ".....",
    #     ".....",
    #     "#...#",
    # ]
    # res = solve(input)
    # print(res) # 1

    input = [
        ".#...",
        "....#",
        ".....",
        "#....",
        "...#.",
    ]
    res = solve(input)
    print(res) # 1

    # input = [
    #     "..#..",
    #     ".....",
    #     "#...#",
    #     ".....",
    #     "..#..",
    # ]
    # res = solve(input)
    # print(res) # 1

    input = [
        "..#....",
        "....#..",
        ".#....#",
        "...#...",
        "#....#.",
        "..#....",
        "....#..",
    ]
    res = solve(input)
    print(res) # 6


def solution():
    input = Input(Path(__file__).resolve().parent).extract_by_newline()
    res = solve(input)
    print(res)


def driver():
    # tests()
    solution()
