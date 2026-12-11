from pathlib import Path
from aoc.helpers.input import Input
from collections import deque
from math import isqrt


def mutate_graph(src: str, destinations: list[str], graph: dict):
    for dest in destinations:
        if dest not in graph:
            graph[dest] = []
        if src not in graph:
            graph[src] = []
        graph[src].append(dest)
        graph[dest].append(src)


def bfs(graph: dict, corner: str):
    queue = deque([corner])
    distances = {corner: 0}
    while queue:
        current = queue.popleft()
        for neighbor in graph[current]:
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)
    return distances


def calculate_coords(dist_a: int, dist_b: int, n: int) -> tuple[int, int]:
    x = (dist_a - dist_b + n - 1) // 2
    y = dist_a - x
    return x, y


def orientations(x: int, y: int) -> tuple[int, int]:
    return [
        (x, y),
        (-x, y),
        (x, -y),
        (-x, -y),
        (y, x),
        (-y, x),
        (y, -x),
        (-y, -x),
    ]


def find_target(coords: dict, target: str):
    anchors = {
        "1": (47, 30),
        "2": (29, 59),
        "3": (56, 35),
    }
    for i in range(8):
        cx, cy = coords["1"]
        x, y = orientations(cx, cy)[i]
        offset_x = anchors["1"][0] - x
        offset_y = anchors["1"][1] - y
        valid = True
        for light, expected in anchors.items():
            cx, cy = coords[light]
            x, y = orientations(cx, cy)[i]
            actual = (x + offset_x, y + offset_y)
            if actual != expected:
                valid = False
                break
        if valid:
            cx, cy = coords[target]
            x, y = orientations(cx, cy)[i]
            return x + offset_x, y + offset_y


def solve(connections: list[str]):
    graph = {}
    for connection in connections:
        src_light, connected_lights = connection.split("-")
        dest_lights = connected_lights.split(",")
        mutate_graph(src_light, dest_lights, graph)

    # size of my square
    n = isqrt(len(graph))

    corners = [node for node in graph if len(graph[node]) == 2]
    corner_a = corners[0]
    distances_a = bfs(graph, corner_a)

    # find an adjacent corner
    corner_b = corner_b = next(
        corner for corner in corners
            if distances_a[corner] == n - 1
    )
    distances_b = bfs(graph, corner_b)

    coords = {}
    for light in graph:
        coords[light] = calculate_coords(distances_a[light], distances_b[light], n)

    current = {}
    for light in ["1", "2", "3", "2026"]:
        current[light] = calculate_coords(distances_a[light], distances_b[light], n)

    res = find_target(coords, "2026")
    return res


def tests():
    input = [
        "7-8",
        "6-9,8",
        "1-4,6",
        "5-7,6,2",
        "9-2,4",
        "3-1",
        "8-3",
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
