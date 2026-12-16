#!/usr/bin/env python3
"""Maze Dash: shortest S->G route crossing at most one wall cell.

Entry for the make.fun bounty "Maze Dash: Fastest Python Pathfinder"
($5, https://make.fun/bounty/u-kiencx-maze-dash-fastest-python-pathfinder-8ce23784),
by @piratedyan-02.

Reads T mazes from stdin (H W then H rows of S/G/./#), prints the
minimum 4-directional step count per maze, or -1. Two-layer BFS:
layer 0 = wall not yet used, layer 1 = wall already stepped on.
Early exit the moment G is dequeued (BFS order = shortest first).
Standard library only, deterministic.
"""
import sys


def solve_one(h, w, rows):
    # Flatten to bytes; locate S and G.
    grid = b"".join(rows)
    start = grid.find(b"S")
    goal = grid.find(b"G")
    n = h * w
    # visited: 0 unseen, 1 seen in layer0, 2 seen in layer1 (both = 3)
    seen = bytearray(n)
    seen[start] = 1
    # Queue entries encode (pos << 1) | wall_used; parallel dist via levels.
    queue = [start << 1]
    head = 0
    dist = 0
    wall = 35  # '#'
    last_row_start = n - w
    while head < len(queue):
        level_end = len(queue)
        while head < level_end:
            code = queue[head]
            head += 1
            pos = code >> 1
            if pos == goal:
                return dist
            used = code & 1
            bit = 2 if used else 1
            col = pos % w
            # Neighbours: left, right, up, down.
            if col:
                nb = pos - 1
                if grid[nb] == wall:
                    if not used and not seen[nb] & 2:
                        seen[nb] |= 2
                        queue.append((nb << 1) | 1)
                elif not seen[nb] & bit:
                    seen[nb] |= bit
                    queue.append((nb << 1) | used)
            if col != w - 1:
                nb = pos + 1
                if grid[nb] == wall:
                    if not used and not seen[nb] & 2:
                        seen[nb] |= 2
                        queue.append((nb << 1) | 1)
                elif not seen[nb] & bit:
                    seen[nb] |= bit
                    queue.append((nb << 1) | used)
            if pos >= w:
                nb = pos - w
                if grid[nb] == wall:
                    if not used and not seen[nb] & 2:
                        seen[nb] |= 2
                        queue.append((nb << 1) | 1)
                elif not seen[nb] & bit:
                    seen[nb] |= bit
                    queue.append((nb << 1) | used)
            if pos < last_row_start:
                nb = pos + w
                if grid[nb] == wall:
                    if not used and not seen[nb] & 2:
                        seen[nb] |= 2
                        queue.append((nb << 1) | 1)
                elif not seen[nb] & bit:
                    seen[nb] |= bit
                    queue.append((nb << 1) | used)
        dist += 1
    return -1


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    t = int(data[0])
    idx = 1
    out = []
    for _ in range(t):
        if idx >= len(data):
            break
        h = int(data[idx]); w = int(data[idx + 1]); idx += 2
        rows = data[idx:idx + h]; idx += h
        out.append(str(solve_one(h, w, rows)))
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
