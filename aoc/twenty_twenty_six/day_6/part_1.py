from pathlib import Path
from aoc.helpers.input import Input
from collections import deque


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


def solve(connections: list[str]):
    graph = {}
    for connection in connections:
        src_light, connected_lights = connection.split("-")
        dest_lights = connected_lights.split(",")
        mutate_graph(src_light, dest_lights, graph)

    corners = [node for node in graph if len(graph[node]) == 2]
    distances = [bfs(graph, corner) for corner in corners]

    for light in graph:
        # single distance from each corner
        if len({d[light] for d in distances}) == 1:
            return light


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
    tests()
    # solution()
