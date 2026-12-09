# 64-Maze Blitz — Fastest Python Solver

[![make.fun bounty](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/herusetiawan27/64-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/herusetiawan27/64-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for the make.fun bounty [64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142).

`main.py` (Python 3.13, standard library only) reads the single batch file in
`/input/<id>.in` and writes one answer per maze to `/output/<id>.out`: the
minimum number of 4-directional steps from `S` to `E`, or `-1` if unreachable.

## Approach

A hybrid exact solver:

- **Bit-parallel bidirectional BFS** over Python big integers: the whole grid
  is one bitmask, and each BFS layer expands in all four directions with a few
  shifts/ANDs, two layers per side per iteration.
- **Scalar bidirectional BFS** over a flat wall-padded grid for corridor-like
  mazes (perfect/braided/serpentine), where frontier bit counts stay tiny and
  big-int shifts over the full grid would waste time; a density/square-count
  probe and a frontier-size probe choose this path.
- **Manhattan shortcut** for near-open grids: if a monotone path from `S` to
  `E` exists, its length is the Manhattan distance, which is optimal.

All paths are exact; the solver was verified against a plain BFS reference on
the kit examples and randomized mazes.
