# Day 2: Fulminating Farmland
import collections as coll
import copy
import os
import pathlib

WAYPOINTS = "roygbv"
LENGTH = len(WAYPOINTS)


def main():
    program = parse(pathlib.Path(os.path.dirname(__file__)) / "input.txt")
    part_one(copy.deepcopy(program))
    part_two(copy.deepcopy(program))


def parse(file_path):
    with open(file_path) as file:
        program = list(file.readline().strip())
    return program


def part_one(program):
    pos = 0
    for c in program:
        while True:
            pos += 1
            if WAYPOINTS[pos % LENGTH] == c:
                break
    print(f"Part one: {pos}")


def part_two(program):
    visit_order = WAYPOINTS[0] + WAYPOINTS[:0:-1]
    counts = coll.Counter(program)
    answer = 1
    for c in visit_order:
        answer -= 1
        answer += counts[c] * LENGTH
    print(f"Part two: {answer}")


if __name__ == "__main__":
    main()
