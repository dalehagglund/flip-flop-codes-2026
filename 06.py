import sys
from dataclasses import dataclass
from typing import Self, Iterator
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
        grid = [ list(line[:-1]) for line in f ]

    nrow, ncol = len(grid), len(grid[0])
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

def one(items):
    items = iter(items)
    sentinel = object()

    item = next(items, sentinel)
    next_item = next(items, sentinel)
    if item is sentinel or next_item is not sentinel:
        # zero items or more than one
        return None
    return item

class StopSearch(Exception): pass
def catch(exceptions, f, *args):
    try:
        return None, f(*args)
    except exceptions as exc:
        return exc, None

def bfs(start, expand, key=lambda x: x):
    from collections import deque

    queue = deque()
    def push_back(item): queue.append(item)
    def pop_front(): return queue.popleft()

    visited = set()
    searching = True
    push_back(start)

    while len(queue) > 0 and searching:
        item = pop_front()
        if key(item) in visited:
            continue
        visited.add(key(item))
        # print(f"... visiting {item}")
        new_items = expand(item) # must be a generator
        while searching:
            exc, new_item = catch((StopSearch, StopIteration), next, new_items)
            # print(f"... expanding {exc, new_item}")
            match exc:
                case None: push_back(new_item)
                case StopSearch(): searching = False; break
                case StopIteration(): break

    return not searching, visited

def isprime(n: int) -> bool:
    from math import sqrt
    return all(n % d != 0 for d in range(2, int(sqrt(n)) + 1))

def part1(nrow, ncol, start, grid, bluetooth=False, checkprime=False) -> int:
    CCW, CW = -1, +1
    OFF, LOW, HIGH = range(3)

    receivers      = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    transmitters   = "abcdefghijklmnopqrstuvwxyz"
    gears = "#3" if bluetooth else "#"

    def adjacent_gears(pos):
        for n in neighbours(pos, grid):
            if grid[n.xy] not in gears: continue
            yield n

    lights = []
    btout = {}
    btin = {}

    # print(f"... {bluetooth = } {transmitters = }")

    for ij in product(range(nrow), range(ncol)):
        ch = grid[ij]
        coord = Coord(*ij)
        if ch == "*":
            lights.append(coord)
        elif bluetooth and ch in transmitters:
            assert ch not in btout
            btout[ch] = coord
        elif bluetooth and ch in receivers:
            assert ch not in btin
            group_start = one(adjacent_gears(coord))
            group_size = len(bfs(group_start, adjacent_gears)[1])
            btin[ch] = (coord, group_start, group_size)

    rotation = dict()
    def expand(state):
        pos, rotdir = state
        rotation[pos] = rotdir

        for n in neighbours(pos, grid):
            ch = grid[n.xy]

            if ch in gears:
                # ordinary gears
                yield (n, -rotdir)
                continue
            if not (bluetooth and ch in transmitters):
                # not a bluetooth transmitter
                continue
            _, next_gear, group_size = btin[ch.upper()]
            if checkprime and isprime(group_size):
                # bt link disabled
                continue
            yield (next_gear, -rotdir)

    bfs((start, CCW), expand, key=lambda t: t[0])

    def light_state(pos):
        assert grid[pos.xy] == "*"
        if any(n in rotation and rotation[n] == CW for n in adjacent_gears(pos)):
            return HIGH
        if any(n in rotation and rotation[n] == CCW for n in adjacent_gears(pos)):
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

    parts = [
        ("part1", part1, nrow, ncol, start, grid),
        ("part2", partial(part1, bluetooth=True), nrow, ncol, start, grid),
        ("part3", partial(part1, bluetooth=True, checkprime=True), nrow, ncol, start, grid),
    ]

    total = 0
    for part in parts:
        total += run(*part)

    print(f'{"TOTAL":<15} elapsed {total:f}')

if __name__ == '__main__':
    main()
