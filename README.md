[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Djebrix/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Djebrix/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# mst-blitz-solver

Fast, exact minimum spanning tree solver for the
[Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
bounty on make.fun.

## Task

Read one undirected weighted graph and write the exact total weight of its
minimum spanning tree, or `-1` when the graph is not connected.

- Input: `/input/<id>.in` — first line `n m`, then `m` lines `u v w`
  (0-based vertices, `0 <= w < 2^62`).
- Output: one integer on one line in `/output/<id>.out`.
- Limits: up to 50,000 vertices and 100,000 edges per test; the answer can
  exceed 2^63 and is written in full.

## Algorithm

Kruskal's algorithm with an iterative union-find (path halving + union by
size). Edges are sorted by weight and scanned once; the scan stops as soon
as `n - 1` edges are taken.

Speed comes from keeping every hot loop in C where possible:

- Bulk parsing: the whole file is split and converted with
  `map(int, data.split())`, and `(weight, u, v)` tuples are built with
  `zip` over strided slices — no per-edge Python loop.
- Sorting is the C-implemented `list.sort()` on `(weight, u, v)` tuples.
- The union-find loop is the only per-edge Python code, and it exits early
  once the tree is complete.

Weights are exact Python integers throughout — never floats — so totals
past 2^63 stay exact. Loops and repeated edges are handled naturally:
a loop's endpoints are already in the same set, so it is never taken.

## Run

```sh
python3.13 main.py
```

Standard library only, no network. (Falls back to stdin/stdout when no
`/input/*.in` file is present, e.g. for local testing.)

## License

MIT — see [LICENSE](LICENSE).
