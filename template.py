# Day <DAY>: <NAME>
import copy
import os
import pathlib


def main():
    data = parse(pathlib.Path(os.path.dirname(__file__)) / "input.txt")
    part_one(copy.deepcopy(data))
    # part_two(copy.deepcopy(data))


def parse(file_path):
    data = []
    with open(file_path) as file:
        for line in file:
            line = line.strip()
            data.append(line)
    return data


def part_one(data):
    answer = 0
    print(f"Part one: {answer}")


def part_two(data):
    answer = 0
    print(f"Part two: {answer}")


if __name__ == "__main__":
    main()
