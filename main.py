"""Maze Shortest Path Speedrun — big-integer bitset BFS.

Harness contract: for each test the program reads one whole input file from
/input/<id>.in and writes its answers to /output/<id>.out. The input layout is
the brief's: first line T, then T mazes; each maze starts with 'H W' followed by
H rows of W ASCII characters ('#' wall, '.' open, one 'S', one 'G').

Strategy: breadth-first search carried entirely in one Python big integer.
The padded grid (a wall border around it, so neighbour shifts never need a
bounds check) is packed bit-per-cell into an int; the frontier of the current
BFS level is a bitmask too. One level is expanded with four shifts and two
masks — left, right, up, down neighbours ANDed with the still-free cells —
which is O(cells) big-int work per level instead of O(cells) Python-level
loop iterations per cell. The goal bit is tested once per level.
"""

import os

# '#' -> 0, '.'/'S'/'G' -> 1, as byte values
TRANS_CELL = bytes.maketrans(b'#.SG', b'\x00\x01\x01\x01')
# 0/1 bytes -> '0'/'1' ascii for int(..., 2)
_TRANS_BIT = bytearray(256)
for _i in range(256):
    _TRANS_BIT[_i] = 0x31 if _i == 1 else 0x30
TRANS_BIT = bytes(_TRANS_BIT)


def solve_one(text: str) -> str:
    data = text.split()
    pos = 0
    t = int(data[pos]); pos += 1
    out = []
    for _ in range(t):
        h = int(data[pos]); w = int(data[pos + 1]); pos += 2
        rows = data[pos:pos + h]; pos += h
        grid = b"".join(r.encode() for r in rows)
        s_idx = grid.index(83)    # 'S'
        g_idx = grid.index(71)    # 'G'
        wp = w + 2                # padded width (wall border)
        n = wp * (h + 2)          # padded cell count
        trans = grid.translate(TRANS_CELL)
        bits = bytearray(n)
        for r in range(h):
            base = (r + 1) * wp + 1
            bits[base:base + w] = trans[r * w:(r + 1) * w]
        open_int = int(bytes(bits).translate(TRANS_BIT)[::-1], 2)
        sp = (s_idx // w + 1) * wp + (s_idx % w + 1)
        gp = (g_idx // w + 1) * wp + (g_idx % w + 1)
        sbit = 1 << sp
        gbit = 1 << gp
        free = open_int ^ sbit    # the start cell is not a wall to re-enter
        frontier = sbit
        dist = 0
        ans = -1
        while frontier:
            if frontier & gbit:
                ans = dist
                break
            frontier = (((frontier << 1) | (frontier >> 1) |
                         (frontier << wp) | (frontier >> wp)) & free)
            free ^= frontier
            dist += 1
        out.append(ans)
    return "\n".join(map(str, out)) + "\n"


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    for name in sorted(os.listdir(in_dir)):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(in_dir, name), "rb") as fh:
            text = fh.read().decode()
        case_id = name[:-3]
        answer = solve_one(text)
        with open(os.path.join(out_dir, case_id + ".out"), "w") as fh:
            fh.write(answer)


main()
