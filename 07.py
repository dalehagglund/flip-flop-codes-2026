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
        moves = next(f).strip()
        next(f)                 # skip blank line

        s = iter(f)
        s = map(str.strip, s)
        s = map(lambda line: line.split(","), s)
        s = map(partial(map, int), s)
        return moves, [Coord(*xy) for xy in s]

def part1(moves, sushi_coords):
    # print(moves, sushi_coords)

    dir = {
        "^": Coord( 0, +1),
        "v": Coord( 0, -1),
        "<": Coord(-1,  0),
        ">": Coord(+1,  0),
    }

    eaten = 0
    pos = Coord(0, 0)
    sushi_coords = iter(sushi_coords)
    sushi_pos = next(sushi_coords)
    for move in moves[:len(moves) // 2]:
        # print(eaten, pos, sushi_pos, move)
        pos = pos + dir[move]
        if pos == sushi_pos:
            eaten += 1
            sushi_pos = next(sushi_coords)

    return eaten
    
        
def run(label, func, *args) -> float:
    from time import perf_counter as now

    start = now()
    result = func(*args)
    elapsed = now() - start

    print(f"{label:<15} elapsed {elapsed:f}   result {result}")
    return elapsed

def main():
    moves, sushi_coords = read_input(sys.argv[1])

    parts = [
        ("part1", part1, moves, sushi_coords),
    ]

    total = 0
    for part in parts:
        total += run(*part)

    print(f'{"TOTAL":<15} elapsed {total:f}')

if __name__ == '__main__':
    main()
