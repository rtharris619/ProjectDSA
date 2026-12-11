from pathlib import Path
from aoc.helpers.input import Input
from math import inf


def find(locations: dict, target_node):

    command, a, b = target_node
    print(command, a, b)

    loc_a = locations[a]
    loc_a_command = loc_a[0]

    loc_b = locations[b]
    loc_b_command = loc_b[0]

    if loc_a_command == "AT" and loc_b_command == "AT":
        return (loc_a[1], loc_b[1])

    if loc_b_command == "FROM":
        find(locations, loc_b)

    


def solve(instructions: list[str]):
    locations = {}
    for instruction in instructions:        
        elements = instruction.split(" ")

        if "is at" in instruction:            
            node = elements[0]
            x, y = elements[-1].split(",")
            locations[node] = ("AT", (x, y))

        elif "between" in instruction:
            a, b = (elements[-3], elements[-1])
            locations[elements[0]] = ("BETWEEN", a, b)

        elif "is" in instruction:
            x, y = elements[-3].split(",")
            locations[elements[0]] = ("FROM", (x, y), elements[-1])
        
    # print(coords)
    shovel = locations["SHOVEL"]
    find(locations, shovel)
    

def tests():
    input = [
        "A is at 10606,13707",
        "B is +17,-161 from A",
        "C is -91,+60 from D",
        "E is at 10379,13888",
        "G is +0,-0 from H",
        "SHOVEL is between F and C",
        "F is at 9960,13817",
        "D is between E and B",
    ]
    res = solve(input)
    print(res)


def solution():
    input = Input(Path(__file__).resolve().parent).extract_by_newline()
    res = solve(input)
    print(res)


def driver():
    tests()
    # solution()
