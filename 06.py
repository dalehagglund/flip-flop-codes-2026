import sys
from dataclasses import dataclass
from typing import Self
from itertools import product
from functools import partial
from collections import deque

@dataclass(frozen=True, slots=True)
class Coord:
    x: int
    y: int

    def __add__(self, other: Self) -> Self:
        return Coord(self.x + other.x, self.y + other.y)

    @property
    def xy(self):
        return (self.x, self.y)

def read_input(filename):
    with open(filename) as f:
        grid = [
            list(line[:-1])
            for line
            in f
        ]

    nrow, ncol = len(grid), len(grid[0])
    print(nrow, ncol)
    d = {
        (i, j): grid[i][j]
        for i in range(nrow)
        for j in range(ncol)
    }

    start = None
    for ij in product(range(nrow), range(ncol)):
        if d[ij] == "S":
            d[ij] = "#"
            start = Coord(*ij)
            break
    else:
        assert False, "No start node?"    

    return nrow, ncol, start, d

directions = [
    Coord(0, -1), Coord(0, +1), Coord(-1, 0), Coord(+1, 0)
]

def neighbours(coord, grid):
    for dir in directions:
        n = coord + dir
        if n.xy not in grid: continue
        yield n


def part1(nrow, ncol, start, grid) -> int:
    CCW, CW = -1, +1
    OFF, LOW, HIGH = range(3)

    # collect the lights in left to right, top to bottom, ie, row
    # major order
    lights = [
        Coord(*ij)
        for ij
        in product(range(nrow), range(ncol))
        if grid[ij] == "*"
    ]

    visited = set()
    rotation = dict()

    queue = deque()
    def push_back(item): queue.append(item)
    def pop_front(): return queue.popleft()

    push_back((start, CCW))
    while len(queue) > 0:
        pos, rotdir = pop_front()
        if pos in visited or grid[pos.xy] != "#":
            continue

        rotation[pos] = rotdir
        visited.add(pos)

        for n in neighbours(pos, grid):
            if n in rotation:
                print(f"... {n} already set to {rotation[n]} expecting {-rotdir}")
            push_back((n, -rotdir))

    def adjacent_gears(pos):
        for n in neighbours(pos, grid):
            if grid[n.xy] == "#":
                yield n

    def light_state(pos):
        assert grid[pos.xy] == "*"
        if any(rotation[n] == CW for n in adjacent_gears(pos)):
            return HIGH
        if any(rotation[n] == CCW for n in adjacent_gears(pos)):
            return LOW
        return OFF

    
    digit = { OFF: "", LOW: "0", HIGH: "1" }
    digits = []
    for light in lights:
        state = light_state(light)
        digits.append(digit[state])
    return int("".join(digits), 2)
        
def run(label, func, *args) -> float:
    from time import perf_counter as now

    start = now()
    result = func(*args)
    elapsed = now() - start

    print(f"{label:<15} elapsed {elapsed:f}   result {result}")
    return elapsed

def main():
    nrow, ncol, start, grid = read_input(sys.argv[1])
    total = 0
    parts = [
        ("part1", part1, nrow, ncol, start, grid),
    ]
    for part in parts:
        total += run(*part)

    print(f'{"TOTAL":<15} elapsed {total:f}')

if __name__ == '__main__':
    main()
