"""Maze Shortest Path Speedrun — BFS shortest path in a grid.

Reads T test cases from stdin, writes one integer per case: the minimum number
of moves from S to G, or -1 if unreachable. Moves are up/down/left/right and
cannot cross '#' walls or leave the H x W grid.

Strategy: breadth-first search over the open cells with a flat bytearray for
visited marks and precomputed neighbour offsets. The queue is a list of encoded
cell indices (row * W + col) so no tuples are allocated per cell.
"""

import sys


def main() -> None:
    data = sys.stdin.buffer.read().split()
    pos = 0
    t = int(data[pos]); pos += 1
    out = []
    for _ in range(t):
        h = int(data[pos]); w = int(data[pos + 1]); pos += 2
        n = h * w
        # grid as one flat bytes object; '#' = wall
        rows = data[pos:pos + h]; pos += h
        grid = b"".join(rows)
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
        # BFS with a flat visited bytearray and an index queue.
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
                # four neighbours without bounds-check arithmetic per step:
                # row edges handled by testing the encoded index range.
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
    sys.stdout.write("\n".join(map(str, out)) + "\n")


main()
