import sys
from dataclasses import dataclass
from typing import Self
from itertools import product, chain, repeat, pairwise
from functools import partial, cache
from collections import deque, defaultdict

def read_input(filename):
    with open(filename) as f:
        s = iter(f)
        s = map(str.strip, s)
        s = map(str.split, s)
        return list(s)

def part1(lines):
    counts = {
        "A": 1,
        "B": 1,
    }

    rules = defaultdict(list)
    for row in lines:
        stoat, *replacements = row
        rules[stoat].append(replacements)

    for i in range(7):
        newcounts = defaultdict(lambda: 0)
        for stoat, count in counts.items():
            rule = rules[stoat][0]
            for new_stoat in rule:
                newcounts[new_stoat] += count
        counts = newcounts

    return sum(counts.values())

def part2(lines, generations=7):
    rules = dict()
    def fz(*items): return frozenset(items)

    for row in lines:
        s1, s2, *insert = row
        rules[fz(s1, s2)] = insert

    @cache
    def count_population(st1, st2, depth):
        if depth == 0:
            return 0
        insertion = rules[fz(st1, st2)]
        result = len(insertion) + sum(
            count_population(a, b, depth - 1)
            for a, b
            in pairwise(chain(st1, insertion, st2))
        )
        return result

    return count_population("A", "B", generations) + 2

def run(label, func, *inputs) -> float:
    from time import perf_counter as now

    start = now()
    result = func(*inputs)
    elapsed = now() - start

    print(f"{label:<15} elapsed {elapsed:f}   result {result}")
    return elapsed

def main():
    inputs = read_input(sys.argv[1])
    parts = [
        ("part1", part1),
        ("part2", part2),
        ("part3", partial(part2, generations=21)),
    ]

    total = 0
    for part in parts:
        total += run(*part, inputs)

    print(f'{"TOTAL":<15} elapsed {total:f}')

if __name__ == '__main__':
    main()
