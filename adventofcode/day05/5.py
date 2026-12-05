# Day 5: Rhythmic Factory
import collections as coll
import copy
import os
import pathlib
import re


def main():
    microwave = parse(pathlib.Path(os.path.dirname(__file__)) / "input.txt")
    part_one(copy.deepcopy(microwave))
    part_two(copy.deepcopy(microwave))


def parse(file_path):
    microwave = []
    with open(file_path) as file:
        line = file.readline().strip()
        for button in line.split(" "):
            numbers = [int(e) for e in re.findall(r"-?\d+", button)]
            if "*" in button:
                microwave.append(lambda x, n=numbers[0]: x * n)
            elif "/" in button:
                assert numbers[0] != 0
                microwave.append(lambda x, n=numbers[0]: x // n)
            elif "->" in button:
                microwave.append(lambda x, n=str(numbers[0]), m=str(numbers[1]): int(str(x).replace(n, m)))
            elif "oct" in button:
                microwave.append(lambda x: int(oct(x)[2:]))
            elif "bksp" in button:
                microwave.append(lambda x: x // 10)
            else:
                microwave.append(lambda x, n=numbers[0]: x * 10 + n)
    return microwave


def part_one(microwave):
    answer = sum(bfs(microwave, max_distance=3))
    print(f"Part one: {answer}")


def part_two(microwave):
    answer = sum(bfs(microwave, max_size=9999))
    print(f"Part two: {answer}")


def bfs(graph, max_size=1e9, max_distance=1e9):
    queue = coll.deque()
    queue.append((0, 0))
    visited = set()
    while queue:
        state, distance = queue.popleft()
        if state in visited:
            continue
        if state > max_size or distance > max_distance:
            continue
        visited.add(state)
        for node in graph:
            queue.append((node(state), distance + 1))
    return visited


if __name__ == "__main__":
    main()
