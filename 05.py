import sys
from dataclasses import dataclass
from typing import Self
from itertools import product
from functools import partial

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
right = dict(["<^", "^>", ">v", "v<"])

def count_visited(start, grid, maxillegal=0) -> int:
    pos = start
    visited = set()

    while True:
        if pos.xy not in grid: break
        if pos in visited and maxillegal == 0: break

        dir_at_pos = grid[pos.xy]
        if pos not in visited:
            visited.add(pos)
            pos = pos + dirmap[dir_at_pos]
        else:
            maxillegal -= 1
            pos = pos + dirmap[right[dir_at_pos]]

    return len(visited)

def part1(nrow, ncol, grid) -> int:
    return count_visited(Coord(0, 0), grid)

def part2(nrow, ncol, grid, count_visited=count_visited) -> int:
    grid = dict(grid)
    start = Coord(0, 0)
    maxvisited = 0

    for i, j in product(range(1, nrow-1), range(1, ncol-1)):
        origdir = grid[i, j]
        for dir in dirmap.keys():
            if dir == origdir: continue
            grid[i, j] = dir
            count = count_visited(start, grid)
            maxvisited = max(count, maxvisited)
        grid[i, j] = origdir

    return maxvisited

def run(label, func, *args) -> float:
    from time import perf_counter as now

    start = now()
    result = func(*args)
    elapsed = now() - start

    print(f"{label:<15} elapsed {elapsed:f}   result {result}")
    return elapsed

def main():
    nrow, ncol, grid = read_input(sys.argv[1])
    part3 = partial(
        part2,
        count_visited=partial(count_visited, maxillegal=3)
    )
    parts = [
        ("part1:",
         part1,
         nrow, ncol, grid),
        ("part2:",
         part2,
         nrow, ncol, grid),
        ("part3:",
         part3,
         nrow, ncol, grid),
    ]

    total = 0
    for part in parts:
        total += run(*part)

    print(f'{"TOTAL":<15} elapsed {total:f}')

if __name__ == '__main__':
    main()
