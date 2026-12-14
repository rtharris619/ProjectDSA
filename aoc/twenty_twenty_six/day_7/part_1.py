from pathlib import Path
from aoc.helpers.input import Input


def find(locations: dict, current: str):

    command, *args = locations[current]

    if command == "AT":
        return args[0]

    elif command == "BETWEEN":
        a, b = args
        res_a = find(locations, a)
        res_b = find(locations, b)
        result = (
            (res_a[0] + res_b[0]) // 2,
            (res_a[1] + res_b[1]) // 2
        )
        locations[current] = ("AT", result)
        return result

    else: # FROM
        offset, b = args
        res_b = find(locations, b)
        result = (
            res_b[0] + int(offset[0]), 
            res_b[1] + int(offset[1])
        )
        locations[current] = ("AT", result)
        return result


def solve(instructions: list[str]):
    locations = {}
    for instruction in instructions:        
        elements = instruction.split(" ")

        if "is at" in instruction:            
            node = elements[0]
            x, y = elements[-1].split(",")
            locations[node] = ("AT", (int(x), int(y)))

        elif "between" in instruction:
            a, b = (elements[-3], elements[-1])
            locations[elements[0]] = ("BETWEEN", a, b)

        elif "is" in instruction:
            x, y = elements[-3].split(",")
            locations[elements[0]] = ("FROM", (x, y), elements[-1])
        
    x, y = find(locations, "SHOVEL")
    return f"{int(x)},{int(y)}"
    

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
    # tests()
    solution()
