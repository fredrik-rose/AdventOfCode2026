# Day 8: Word Pass
import copy
import math
import os
import pathlib


def main():
    seed, start, length = parse(pathlib.Path(os.path.dirname(__file__)) / "input.txt")
    part_one(copy.deepcopy(seed), copy.deepcopy(start), copy.deepcopy(length))
    part_two(copy.deepcopy(seed), copy.deepcopy(start), copy.deepcopy(length))


def parse(file_path):
    with open(file_path) as file:
        seed, start, length = file.readlines()
        seed = seed.strip().split(": ")[-1]
        start = int(start.strip().split(": ")[-1])
        length = int(length.strip().split(": ")[-1])
    return seed, start, length


def part_one(seed, start, length):
    answer = solve(seed, start, length)
    print(f"Part one: {answer}")


def part_two(seed, start, length):
    start += 100_000_000_000_000
    answer = solve(seed, start, length)
    print(f"Part two: {answer}")


def solve(seed, start, length):
    answer = []
    for i in range(length):
        answer.append(trace(seed, start + i))
    return "".join(answer)


def trace(seed, position):
    # One-indexed.
    if position <= len(seed):
        return seed[position - 1]
    s = len(seed)
    steps = solve_quadratic_equation(1, -2 * (position - s))
    n = math.ceil(max(steps))
    assert n >= 0 and min(steps) <= 0
    end = s + summation(n)
    position = n + (end - position)
    return trace(seed, position)


def solve_quadratic_equation(p, q):
    a = -p / 2
    b = math.sqrt((p / 2) ** 2 - q)
    x1 = a + b
    x2 = a - b
    return x1, x2


def summation(n):
    return (n * (n + 1)) // 2


if __name__ == "__main__":
    main()
