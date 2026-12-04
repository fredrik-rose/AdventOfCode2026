# Day 4: Perilous Pier
import copy
import os
import pathlib


def main():
    barcodes = parse(pathlib.Path(os.path.dirname(__file__)) / "input.txt")
    part_one(copy.deepcopy(barcodes))
    part_two(copy.deepcopy(barcodes))


def parse(file_path):
    barcodes = []
    with open(file_path) as file:
        for line in file:
            line = line.strip()
            barcodes.append(line)
    return barcodes


def part_one(barcodes):
    answer = sum(len(solve(code)) for code in barcodes)
    print(f"Part one: {answer}")


def part_two(barcodes):
    answer = len(solve("".join(barcodes)))
    print(f"Part two: {answer}")


def solve(code):
    for i in range(len(code)):
        template = ["?"] * (i + 1)
        for j, char in enumerate(code):
            if char == "?":
                continue
            index = j % len(template)
            if template[index] == "?":
                template[index] = char
            if char != template[index]:
                break
        else:
            return template
    assert False


if __name__ == "__main__":
    main()
