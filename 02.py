import sys
from dataclasses import dataclass

def read_file(filename) -> str:
    with open(filename) as f:
        return f.readline().strip()

def part1(nsegs, moves):
    temp = [0] * nsegs
    dir = { ">": +1, "<": -1 }

    pos = 0
    for ch in moves:
        pos = (pos + dir[ch]) % nsegs
        temp[pos] += 1

    def sortkey(t):
        seg, temp = t
        return (-temp,  seg)
    seg, segtemp = sorted(list(enumerate(temp)), key=sortkey)[0]

    return (seg + 1) * segtemp

def part2(nsegs, robotmoves):
    dir = { ">": +1, "<": -1 }
    wallmoves = robotmoves[::-1]

    wpos = rpos = 0
    hits = 0
    for rmove, wmove in zip(robotmoves, wallmoves):
        rpos = (rpos + dir[rmove]) % nsegs
        wpos = (wpos + dir[wmove]) % nsegs
        if rpos == wpos:
            hits += 1

    return hits

@dataclass
class Seg:
    id: int
    temp: int = 0

    def heat(self):
        self.temp += 1

def part3(nsegs, robotmoves):
    dir = { ">": +1, "<": -1 }
    segmoves = robotmoves[::-1]

    wall = [ Seg(i) for i in range(nsegs) ]

    rpos = 0
    for rmove, wmove in zip(robotmoves, segmoves):
        rpos = (rpos + dir[rmove]) % nsegs

        # rotate wall segments appropriately
        if dir[wmove] == -1:
            wall = wall[1:] +  [wall[0]]
        else:
            wall = [wall[-1]] + wall[:-1]

        wall[rpos].heat()

    hottest = max(wall, key=lambda seg: seg.temp)
    print(f"... {hottest = }")
    return hottest.temp * (hottest.id + 1)

def main():
    moves = read_file(sys.argv[1])
    print("part1:", part1(100, moves))
    print("part2:", part2(100, moves))
    print("part3:", part3(100, moves))
                       
if __name__ == '__main__':
    main()
