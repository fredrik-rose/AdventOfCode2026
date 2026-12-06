# Day 6: Obscured Airfield
import collections as coll
import copy
import os
import pathlib

import numpy as np


def main():
    graph = parse(pathlib.Path(os.path.dirname(__file__)) / "input.txt")
    part_one(copy.deepcopy(graph))
    part_two_a(copy.deepcopy(graph))
    part_two_b(copy.deepcopy(graph))


def parse(file_path):
    graph = coll.defaultdict(set)
    with open(file_path) as file:
        for line in file:
            node, neighbors = line.strip().split("-")
            neighbors = neighbors.split(",")
            graph[node].update(neighbors)
            for n in neighbors:
                graph[n].add(node)
    return dict(graph)


def part_one(graph):
    while len(graph) > 1:
        borders = find_border_nodes(graph)
        for node in borders:
            remove_node(graph, node)
    assert len(graph) == 1
    answer = next(iter(graph.keys()))
    print(f"Part one: {answer}")


def part_two_a(graph):
    positions = {}
    outer = walk_outer_border(graph)
    while len(graph) > 1:
        positions.update(outer)
        inner = walk_inner_border(graph, outer)
        for node in outer:
            remove_node(graph, node)
        outer = inner
    T = solve(positions["1"][0], positions["2"][0], positions["3"][0])
    position = positions["2026"][0]
    answer = np.array([position.real, position.imag, 1]) @ T
    answer = ",".join(str(int(e)) for e in answer)
    print(f"Part two: {answer}")


def part_two_b(graph):
    sources = {"1": 47 + 30j, "2": 29 + 59j, "3": 56 + 35j}
    extras = dict(sources)
    for node in graph:
        if node in sources:
            continue
        positions = trilateration(graph, sources, node)
        if len(positions) == 1:
            extras[node] = next(iter(positions))
    position = next(iter(trilateration(graph, extras, "2026")))
    answer = f"{int(position.real)},{int(position.imag)}"
    print(f"Part two: {answer}")


def find_border_nodes(graph):
    borders = set()
    for node, neighbors in graph.items():
        if len(neighbors) < 4:  # Edge or corner
            borders.add(node)
    return borders


def walk_outer_border(graph):
    node = find_corner(graph)
    border = {}
    position = 0 + 0j
    vector = 1 + 0j
    while True:
        border[node] = (position, vector)
        position += vector
        for n in graph[node]:
            if n in border:
                continue
            if len(graph[n]) > 3:  # Inner node
                continue
            node = n
            break
        else:
            return border
        if len(graph[node]) == 2:  # Corner
            vector *= 1j
    assert False


def find_corner(graph):
    for node, neighbors in graph.items():
        if len(neighbors) == 2:  # Corner
            return node
    assert False


def walk_inner_border(graph, outer):
    border = {}
    for node, (position, vector) in outer.items():
        for n in graph[node]:
            if n in outer:
                continue
            border[n] = (position + vector * 1j, vector)
    return border


def remove_node(graph, node):
    for n in graph[node]:
        graph[n].remove(node)
    del graph[node]


def solve(a, b, c):
    relative_points = np.array([[a.real, a.imag], [b.real, b.imag], [c.real, c.imag]])
    absolute_points = np.array([[47, 30], [29, 59], [56, 35]])
    N = len(relative_points)
    A = np.hstack([relative_points, np.ones((N, 1))])
    transform_matrix, _, _, _ = np.linalg.lstsq(A, absolute_points, rcond=None)
    transform_matrix = np.round(transform_matrix)
    return transform_matrix


def trilateration(graph, references, x):
    distances = [bfs(graph, r, x) for r in references]
    diamonds = [create_diamond(r, d) for r, d in zip(references.values(), distances)]
    positions = set.intersection(*diamonds)
    return positions


def bfs(graph, start, end):
    queue = coll.deque()
    queue.append((start, 0))
    visited = set()
    while queue:
        node, distance = queue.popleft()
        if node == end:
            return distance
        if node in visited:
            continue
        visited.add(node)
        for n in graph[node]:
            queue.append((n, distance + 1))
    assert False


def create_diamond(position, distance):
    vector = distance + 0j
    diamond = set()
    for _ in range(distance):
        diamond.add(position + vector)
        diamond.add(position - vector)
        diamond.add(position + vector * 1j)
        diamond.add(position - vector * 1j)
        vector += -1 + 1j
    return diamond


if __name__ == "__main__":
    main()
