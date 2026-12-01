# Day 1: Dusty Shed
import collections as coll
import copy
import os
import pathlib


def main():
    counts = parse(pathlib.Path(os.path.dirname(__file__)) / "input.txt")
    part_one(copy.deepcopy(counts))
    part_two(copy.deepcopy(counts))


def parse(file_path):
    with open(file_path) as file:
        numbers = [int(line) for line in file]
    counts = coll.Counter(numbers).most_common()
    return counts


def part_one(counts):
    answer = 1
    for number, _ in counts[:3]:
        answer *= number
    print(f"Part one: {answer}")


def part_two(counts):
    answer = 1
    for number, _ in counts[-3:]:
        answer *= number
    print(f"Part two: {answer}")


if __name__ == "__main__":
    main()
