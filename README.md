[![make.fun](https://make.fun/badge/u-kiencx-maze-dash-fastest-python-pathfinder-8ce23784.svg)](https://make.fun/bounty/u-kiencx-maze-dash-fastest-python-pathfinder-8ce23784)
[![Rank](https://make.fun/badge/u-kiencx-maze-dash-fastest-python-pathfinder-8ce23784/piratedyan-02/makefun-maze-dash/rank.svg)](https://make.fun/bounty/u-kiencx-maze-dash-fastest-python-pathfinder-8ce23784)
[![Reward](https://make.fun/badge/u-kiencx-maze-dash-fastest-python-pathfinder-8ce23784/piratedyan-02/makefun-maze-dash/reward.svg)](https://make.fun/bounty/u-kiencx-maze-dash-fastest-python-pathfinder-8ce23784)

# Maze Dash: Fastest Python Pathfinder

Entry for the make.fun bounty **"Maze Dash: Fastest Python Pathfinder"**
($5, https://make.fun/bounty/u-kiencx-maze-dash-fastest-python-pathfinder-8ce23784),
by @piratedyan-02.

Reads T mazes from stdin and prints, per maze, the minimum
4-directional step count from S to G when the route may step onto at
most one wall cell (or -1 if unreachable). Two-layer BFS (wall unused /
wall used) over a flat byte grid with early exit at G. Python 3.13
standard library only, deterministic.

## Run

```sh
printf '1\n3 5\nS.#.G\n..#..\n..#..\n' | python3 main.py
# 4
```
