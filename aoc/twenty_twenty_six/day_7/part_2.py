from pathlib import Path
from aoc.helpers.input import Input
import numpy as np


# Does not work
def solve_using_constraint_propagation(instructions: list[str]):
    known_locations = {}
    
    while "X" not in known_locations:
        progress = False

        for instruction in instructions:        
            elements = instruction.split(" ")

            if "is at" in instruction:            
                node = elements[0]
                x, y = elements[-1].split(",")
                if node not in known_locations:
                    known_locations[node] = (int(x), int(y))
                    progress = True

            elif "between" in instruction:
                a = elements[0]
                b = elements[-3]
                c = elements[-1]
                if a not in known_locations and b in known_locations and c in known_locations:
                    bx, by = known_locations[b]
                    cx, cy = known_locations[c]
                    value_a = ((bx + cx) // 2, (by + cy) // 2)
                    known_locations[a] = value_a
                    progress = True
                elif a in known_locations and b not in known_locations and c in known_locations:
                    ax, ay = known_locations[a]
                    cx, cy = known_locations[c]
                    value_b = (2 * ax - cx, 2 * ay - cy)
                    known_locations[b] = value_b
                    progress = True
                elif a in known_locations and b in known_locations and c not in known_locations:
                    ax, ay = known_locations[a]
                    bx, by = known_locations[b]
                    value_c = (2 * ax - bx, 2 * ay - by)
                    known_locations[c] = value_c
                    progress = True

            elif "from" in instruction:
                offset_x, offset_y = map(int, elements[-3].split(","))
                a = elements[0]
                b = elements[-1]
                if a in known_locations and b not in known_locations:
                    ax, ay = known_locations[a]
                    value_b = (ax - offset_x, ay - offset_y)
                    known_locations[b] = value_b
                    progress = True
                if b in known_locations and a not in known_locations:
                    bx, by = known_locations[b]
                    value_a = (bx + offset_x, by + offset_y)
                    known_locations[a] = value_a
                    progress = True

        if not progress:
            break

    x = known_locations["X"]
    return x


def parse(instructions: list[str]):
    equations = []
    for instruction in instructions:
        elements = instruction.split()
        a = elements[0]
        if "is at" in instruction:
            x, y = map(int, elements[-1].split(","))
            equations.append((
                {a: 1},
                (x, y)
            ))
        elif "between" in instruction:
            b = elements[-3]
            c = elements[-1]
            equations.append((
                {a: 2, b: -1, c: -1},
                (0, 0)
            ))
        elif "from" in instruction:
            b = elements[-1]
            x, y = map(int, elements[-3].split(","))
            equations.append((
                {a: 1, b: -1},
                (x, y)
            ))
    return equations


def solve(instructions: list[str]):
    equations = parse(instructions)

    nodes = set()
    for coefficients, coords in equations:
        nodes.update(coefficients.keys())

    node_indices = {
        node: i for i, node in enumerate(sorted(nodes))
    }

    matrix = []
    coords = []

    for coefficients, position in equations:
        row = [0] * len(node_indices)
        for node, coefficient in coefficients.items():
            row[node_indices[node]] = coefficient
        matrix.append(row)
        coords.append(position)

    A = np.array(matrix, dtype=float)
    B = np.array(coords, dtype=float)

    result, _, rank, _ = np.linalg.lstsq(A, B, rcond=None)

    if not np.allclose(A @ result, B):
        raise ValueError("Inconsistent equations")

    if rank < len(node_indices):
        # Check whether X is uniquely determined.
        target = np.zeros(len(node_indices))
        target[node_indices["X"]] = 1

        weights = np.linalg.lstsq(A.T, target, rcond=None)[0]

        if not np.allclose(A.T @ weights, target):
            raise ValueError("X is not uniquely determined")

    x, y = result[node_indices["X"]]

    return round(x), round(y)
    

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
