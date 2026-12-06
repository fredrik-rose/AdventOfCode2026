# Advent of Code 26

Solutions for the advent of code 2026 puzzles, implemented in Python. The
puzzles can be found here: https://adventofcode.com/2026

## Static Code Analysis

```
python -m black --line-length 120 --diff adventofcode/ && \
python -m ruff check adventofcode/
```

## Algorithms

### Manhattan Trilateration

Trilateration can be used to find the position of an unknown point if knowing the the position and
distance to three reference points, by finding circle intersections. This is how GPS works. For
Manhattan distances this may however cause issues, as they produce diamonds, not circles. Diamonds
may overlap along a line. One potential solution is to try to trilaterate other points to get more
references, which may solve the ambiguity.

## Python

### Collections

Collection classes could have useful functions, like `Counter's` `most_common()`.


### Do-while Loop

```
while True:
    stuff()
    if fail_condition:
        break
```
