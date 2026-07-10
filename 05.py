import sys
from dataclasses import dataclass
from typing import Self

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

    return nrow, ncol, d

dirmap = dict(
    zip(
        "<^>v",
        [Coord(*t) for t in [(0, -1), (-1, 0), (0, +1), (+1, 0)]]
    )
)

def part1(nrow, ncol, grid) -> int:
    pos = Coord(0, 0)
    visited = set()
    while pos not in visited:
        visited.add(pos)
        pos = pos + dirmap[grid[pos.xy]]
    return len(visited)

def run(label, func, *args) -> float:
    from time import perf_counter as now

    start = now()
    result = func(*args)
    elapsed = now() - start

    print(f"{label:<15} elapsed {elapsed:f}   result {result}")
    return elapsed

def main():
    nrow, ncol, grid = read_input(sys.argv[1])
    parts = [
        ("part1:", part1, nrow, ncol, grid),
    ]

    total = 0
    for part in parts:
        total += run(*part)

    print(f'{"TOTAL":<15} elapsed {total:f}')

if __name__ == '__main__':
    main()
