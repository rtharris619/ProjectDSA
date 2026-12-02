from pathlib import Path
from aoc.helpers.input import Input


def solve(program: str):
    colors = "roygbv"
    total_distance = 0

    prev_robot_pos = 0
    robot_pos = 0
    program_pos = 0

    while program_pos < len(program):
        if robot_pos == len(colors):
            colors *= 2
            
        if program[program_pos] == colors[robot_pos]:
            if robot_pos == 0:
                robot_pos += 1
            else:
                total_distance += (robot_pos - prev_robot_pos)
                prev_robot_pos = robot_pos
                program_pos += 1
                    
        robot_pos += 1
    
    return total_distance


def tests():
    input = "obbvb"
    res = solve(input)
    print(res)
    input = "roygbv"
    res = solve(input)
    print(res)
    input = "vbgyor"
    res = solve(input)
    print(res)
    input = "vvvvvv"
    res = solve(input)
    print(res)


def solution():
    input = Input(Path(__file__).resolve().parent).extract()
    res = solve(input)
    print(res)


def driver():
    tests()
    solution()
