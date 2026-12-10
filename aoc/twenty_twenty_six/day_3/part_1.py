from pathlib import Path
from aoc.helpers.input import Input


TREE = "#"
GROUND = "."


def count_squares(row: int, col: int, forest: list[str]):
    # go left until you hit a tree
    moves: list[int] = []
    move = 0
    for dc in range(col + 1, len(forest[row])):
        move += 1
        if forest[row][dc] == TREE:
            moves.append(move)

    if len(moves) == 0:
        return 0

    count = 0    
    for move in moves:
        # out of bounds
        if row+move >= len(forest) or col+move >= len(forest[0]):
            continue
        # check bottom and diagonal for trees
        if forest[row+move][col] == TREE and forest[row+move][col+move] == TREE:
            count += 1
    return count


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
        ".#..#",
        ".....",
        ".....",
        ".#..#",
        ".....",
    ]
    res = solve(input)
    print(res) # 1

    input = [
        "#..#",
        ".##.",
        ".##.",
        "#..#",
    ]
    res = solve(input)
    print(res) # 2

    input = [
        "#.#.#",
        ".....",
        "#.#.#",
        ".....",
        "#.#.#",
    ]
    res = solve(input)
    print(res) # 5

    input = [
        "#####",
        "#####",
        "#####",
        "#####",
        "#####",
    ]
    res = solve(input)
    print(res) # 30


def solution():
    input = Input(Path(__file__).resolve().parent).extract_by_newline()
    res = solve(input)
    print(res)


def driver():
    # tests()
    solution()
