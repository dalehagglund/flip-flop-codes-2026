import sys

def read_input(filename):
    with open(filename) as f:
        lines = list(map(str.strip, f.readlines()))

    return list(reversed(lines[3:-1]))

def part1(cut, segments) -> int:
    print(f"... {cut = } {len(segments) = }")
    return sum(
        "o" in seg
        for seg
        in segments[cut:]
    )

def part2(segments):
    LEFT, UP, RIGHT = "o-|", "|","|-o"

    side = None
    flips = 0
    for seg in segments:
        if seg == UP: continue
        if side is None:
            side = seg
        elif seg != side:
            side = seg
            flips += 1

    return flips

def part2a(segments):
    from itertools import groupby
    LEFT, UP, RIGHT = "o-|", "|","|-o"

    s = iter(segments)
    s = filter(lambda seg: seg != UP, s)
    s = groupby(s)
    return len(list(s)) - 1
    

def part3(segments):
    segments = list(segments)
    LEFT, UP, RIGHT = "o-|", "|","|-o"
    # print(f"... orig size    {len(segments)}")

    def climb():
        side = None
        lastflower = None

        for i, seg in enumerate(segments):
            if seg == UP: continue            
            if side is None:
                side = seg
            elif seg != side:
                segments[lastflower] = UP
                side = seg
            lastflower = i

        segments[lastflower] = UP

    passes = 0
    while any(seg != UP for seg in segments):
        climb()
        #segments = list(filter(lambda seg: seg != UP, segments))
        passes += 1
        if passes % 100 == 0: print(f"... pass {passes} {len(segments) = }")

    return passes

def part3a(segments):
    from itertools import groupby
    LEFT, UP, RIGHT = "o-|", "|","|-o"
    segments = list(segments)

    def star(f): return lambda t: f(*t)
    def nth(n, v): return v[n]

    def climb():
        s = iter(enumerate(segments))
        s = filter(star(lambda i, seg: seg != UP), s)
        s = groupby(s, key=star(lambda _, seg: seg))
        s = map( star(lambda key, groupiter: (key, list(groupiter))), s )
        s = map( star(lambda key, items: (key, max(nth(0, item) for item in items))), s )
        for _, i in s:
            segments[i] = UP

    passes = 0
    while any(seg != UP for seg in segments):
        climb()
        passes += 1
    return passes

def part3b(segments):
    from itertools import groupby
    LEFT, UP, RIGHT = "o-|", "|","|-o"

    s = iter(segments)
    s = filter(lambda seg: seg != UP, s)
    s = groupby(s)
    runs = [ (key, len(list(items))) for key, items in s ]

    # note that by definition, runs must alternate which leaf type
    # they are, otherwise groupby would have combined them already.
        
    passes = 0
    while len(runs) > 0:
        minsize = min(runs, key=lambda t: t[1])[1]
        newruns = []

        def attempt_coalesce(leaf, count):
            assert len(newruns) > 0
            prevleaf, prevcount = newruns[-1]
            if leaf == prevleaf:
                count += prevcount
                newruns.pop()
            return leaf, count
        
        for leaf, count in runs:
            # print(f"   ... {leaf, count = }")
            count -= minsize
            if count == 0:
                continue
            if len(newruns) > 0:
                leaf, count = attempt_coalesce(leaf, count)
            newruns.append((leaf, count))

        passes += minsize
        runs = newruns

    return passes

def run(label, func, *args) -> float:
    from time import perf_counter as now

    start = now()
    result = func(*args)
    elapsed = now() - start

    print(f"{label:<15} elapsed {elapsed:f}   result {result}")
    return elapsed

def main():
    segments = read_input(sys.argv[1])
    cut = 8 if len(segments) < 20 else 400
    total = 0

    # print("... segments")
    # for i, seg in enumerate(segments):
    #     print(f"   ... {i:4d} {seg}")

    total += run("part1",  part1,  cut, segments)
    total += run("part2",  part2,  segments)
    total += run("part2a", part2a, segments)

    if len(segments) <= 2000:
        # parts 3 and 3a are too slow on the huge input files
        total += run("part3",  part3,  segments)
        total += run("part3a", part3a, segments)
    total += run("part3b", part3b, segments)

    print(f'{"TOTAL":<15} elapsed {total:f}')

if __name__ == '__main__':
    main()
