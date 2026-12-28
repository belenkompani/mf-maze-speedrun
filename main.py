"""Maze Shortest Path Speedrun — BFS shortest path in a grid.

Harness contract: for each test the program reads one whole input file from
/input/<id>.in and writes its answers to /output/<id>.out. The input layout is
the brief's: first line T, then T mazes; each maze starts with 'H W' followed by
H rows of W ASCII characters ('#' wall, '.' open, one 'S', one 'G').

Strategy: breadth-first search over open cells with a flat bytearray for visited
marks and precomputed neighbour offsets. The queue holds encoded cell indices
(row * W + col), so no tuples are allocated per cell, and the goal check happens
when a cell is enqueued rather than dequeued, which saves one level of work.
"""

import os


def solve_one(text: str) -> str:
    data = text.split()
    pos = 0
    t = int(data[pos]); pos += 1
    out = []
    for _ in range(t):
        h = int(data[pos]); w = int(data[pos + 1]); pos += 2
        n = h * w
        rows = data[pos:pos + h]; pos += h
        grid = b"".join(r.encode() for r in rows)
        start = -1
        goal = -1
        for i in range(n):
            c = grid[i]
            if c == 83:      # 'S'
                start = i
            elif c == 71:    # 'G'
                goal = i
        if start < 0 or goal < 0:
            out.append(-1)
            continue
        seen = bytearray(n)
        seen[start] = 1
        queue = [start]
        dist = 0
        found = -1
        while queue and found < 0:
            nxt = []
            dist += 1
            for cell in queue:
                r, c = divmod(cell, w)
                if r > 0:
                    nb = cell - w
                    if not seen[nb] and grid[nb] != 35:   # '#'
                        if nb == goal:
                            found = dist; break
                        seen[nb] = 1; nxt.append(nb)
                if r + 1 < h:
                    nb = cell + w
                    if not seen[nb] and grid[nb] != 35:
                        if nb == goal:
                            found = dist; break
                        seen[nb] = 1; nxt.append(nb)
                if c > 0:
                    nb = cell - 1
                    if not seen[nb] and grid[nb] != 35:
                        if nb == goal:
                            found = dist; break
                        seen[nb] = 1; nxt.append(nb)
                if c + 1 < w:
                    nb = cell + 1
                    if not seen[nb] and grid[nb] != 35:
                        if nb == goal:
                            found = dist; break
                        seen[nb] = 1; nxt.append(nb)
            queue = nxt
        out.append(found)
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
