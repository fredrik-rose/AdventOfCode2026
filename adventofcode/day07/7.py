# Day 7: Lava Flows
import copy
import os
import pathlib
import re

import numpy as np


def main():
    knowns, unknowns, equations = parse(pathlib.Path(os.path.dirname(__file__)) / "input.txt")
    part_one(copy.deepcopy(knowns), copy.deepcopy(unknowns), copy.deepcopy(equations))
    part_two(copy.deepcopy(knowns), copy.deepcopy(unknowns), copy.deepcopy(equations))


def parse(file_path):
    nodes = set()
    knowns = {}
    equations = []
    with open(file_path) as file:
        for line in file:
            line = line.strip()
            numbers = [int(e) for e in re.findall(r"-?\d+", line)]
            parts = line.split(" ")
            x = parts[0]
            nodes.add(x)
            if "at" in line:
                knowns[x] = numbers[0] + numbers[1] * 1j
            elif "from" in line:
                y = parts[-1]
                c = numbers[0] + numbers[1] * 1j
                nodes.add(y)
                equations.append(("F", x, y, c))
            elif "between" in line:
                y = parts[-3]
                z = parts[-1]
                nodes.add(y)
                nodes.add(z)
                equations.append(("B", x, y, z))
            else:
                assert False
    unknowns = nodes - set(knowns)
    return knowns, unknowns, equations


def part_one(knowns, unknowns, equations):
    position = solve(knowns, unknowns, equations, "SHOVEL")
    answer = f"{round(position.real)},{round(position.imag)}"
    print(f"Part one: {answer}")


def part_two(knowns, unknowns, equations):
    position = solve(knowns, unknowns, equations, "X")
    answer = f"{round(position.real)},{round(position.imag)}"
    print(f"Part two: {answer}")


def solve(knowns, unknowns, equations, target):
    unknowns = sorted(unknowns)
    a, b = build_matrices(knowns, unknowns, equations)
    solution, _, _, _ = np.linalg.lstsq(np.array(a), np.array(b), rcond=None)
    position = solution[unknowns.index(target)]
    return position


def build_matrices(knowns, unknowns, equations):
    a_m = []
    b_m = []
    for eq in equations:
        row = [0 + 0j] * len(unknowns)
        if eq[0] == "F":
            # ("F", x, y, c)
            x = eq[1]
            y = eq[2]
            c = eq[3]
            if x in unknowns and y in unknowns:
                row[unknowns.index(x)] = -1
                row[unknowns.index(y)] = 1
                b = -c
            elif x in unknowns:
                row[unknowns.index(x)] = 1
                b = knowns[y] + c
            elif y in unknowns:
                row[unknowns.index(y)] = 1
                b = knowns[x] - c
            else:
                assert False
        elif eq[0] == "B":
            # ("B", x, y, z)
            x = eq[1]
            y = eq[2]
            z = eq[3]
            if x in unknowns and y in unknowns and z in unknowns:
                row[unknowns.index(x)] = -1
                row[unknowns.index(y)] = 1 / 2
                row[unknowns.index(z)] = 1 / 2
                b = 0
            elif y in unknowns and z in unknowns:
                row[unknowns.index(y)] = 1 / 2
                row[unknowns.index(z)] = 1 / 2
                b = knowns[x]
            elif x in unknowns and y in unknowns:
                row[unknowns.index(x)] = 2
                row[unknowns.index(y)] = -1
                b = knowns[z]
            elif x in unknowns and z in unknowns:
                row[unknowns.index(x)] = 2
                row[unknowns.index(z)] = -1
                b = knowns[y]
            elif x in unknowns:
                row[unknowns.index(x)] = 2
                b = knowns[y] + knowns[z]
            elif y in unknowns:
                row[unknowns.index(y)] = 1
                b = 2 * knowns[x] - knowns[z]
            elif z in unknowns:
                row[unknowns.index(z)] = 1
                b = 2 * knowns[x] - knowns[y]
            else:
                assert False
        else:
            assert False
        a_m.append(row)
        b_m.append(b)
    return a_m, b_m


if __name__ == "__main__":
    main()
