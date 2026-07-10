import sys
from string import (
    ascii_lowercase as lowercase,
    ascii_uppercase as uppercase,
    digits,
)

def read_input(filename) -> list[str]:
    with open(filename) as f:
        return list(map(str.strip, f))

def part1_score(pw: str) -> int:
    s = 0
    if any(ch in lowercase for ch in pw): s += 1
    if any(ch in uppercase for ch in pw): s += 1
    if any(ch in digits for ch in pw):    s += 1
    return s * len(pw)

def part2_score(pw: str) -> int:
    from collections import Counter
    import re

    s = 0
    count = Counter(pw)

    if any(ch in lowercase for ch in pw): s += 1
    if any(ch in uppercase for ch in pw): s += 1
    if any(ch in digits for ch in pw):    s += 1
    
    if count["7"] > 0 and all(count[d] == 0 for d in "012345689"):
        s += 7

    repeats = [m[0] for m in re.findall(r"((.)\2\2+)", pw)]
    if len(repeats) > 0:
        s += len(max(repeats, key=len)) ** 2

    if re.search("red|green|blue", pw) is not None:
        s *= 3

    return s * len(pw)

def part1(passwords: list[str], score) -> str:
    return max(passwords, key=score)

def part3(passwords: list[str]) -> str:
    scores = dict()
    letters = lowercase + uppercase + digits

    for ch in letters:
        total_score = 0
        for pw in passwords:
            total_score += part2_score(pw + ch)
        scores[ch] = total_score

    return max(scores.values())

def main():
    passwords = read_input(sys.argv[1])
    print("part1:", part1(passwords, part1_score))
    print("part2:", part1(passwords, part2_score))
    print("part3:", part3(passwords))

if __name__ == '__main__':
    main()
