# Day 3: Foggy Forest
import copy
import os
import pathlib


def main():
    grid = parse(pathlib.Path(os.path.dirname(__file__)) / "input.txt")
    part_one(copy.deepcopy(grid))
    part_two(copy.deepcopy(grid))


def parse(file_path):
    grid = set()
    with open(file_path) as file:
        for y, line in enumerate(file):
            for x, char in enumerate(line.strip()):
                if char == "#":
                    grid.add(x + y * 1j)
    return grid


def part_one(grid):
    answer = count_squares(grid)
    print(f"Part one: {answer}")


def part_two(grid):
    answer = count_squares(grid, axis_aligned=False)
    print(f"Part two: {answer}")


def count_squares(grid, axis_aligned=True):
    squares = 0
    for c1 in grid:
        for c2 in grid:
            if not (c2.real > c1.real and c2.imag >= c1.imag):
                continue
            if axis_aligned and c1.imag != c2.imag:
                continue
            vector = (c2 - c1) * 1j  # Rotate 90 degrees.
            c3 = c1 + vector
            c4 = c2 + vector
            if c3 in grid and c4 in grid:
                squares += 1
    return squares


if __name__ == "__main__":
    main()
