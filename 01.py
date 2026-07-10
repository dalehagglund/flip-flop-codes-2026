import sys

def read_input(filename: str) -> list[int]:
    with open(filename) as f:
        s = f
        s = map(str.strip, f)
        s = map(int, s)
        return list(s)

def part1(temps: list[int]) -> int:
    return sum(
        60 - t
        for t in temps
        if t < 60
    )

def part2(temps: list[int]) -> int:
    return sum(
        (60 - t) if t < 60 else 5 * (t - 60) if t > 60 else 0
        for t
        in temps
    )

def part3(temps: list[int]) -> int:
    n = len(temps) // 2
    current, desired = temps[:n], temps[n:]
    assert len(current) == len(desired)

    return sum(
        (d - t) if t < d else 5 * (t - d) if t > d else 0
        for t, d
        in zip(current, desired)
    )

def main():
    temps = read_input(sys.argv[1])
    print("part1:", part1(temps))
    print("part2:", part2(temps))
    print("part3:", part3(temps))

if __name__ == '__main__':
    main()
