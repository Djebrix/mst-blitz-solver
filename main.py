"""Minimum spanning tree solver.

Reads one undirected weighted graph from /input/<id>.in (the only file in
/input) and writes the exact total weight of its minimum spanning tree, or
-1 when the graph is not connected, to /output/<id>.out.

Algorithm: Kruskal's algorithm. Edges are sorted by weight and scanned once
with an iterative union-find (path halving + union by size). The scan stops
as soon as n - 1 edges are taken, so dense graphs only pay for the sort plus
a short prefix of the scan.

Speed notes (CPU time is the score, so every hot path is kept in C where
possible):

- Bulk parsing: the whole file is split and converted with C-level
  map(int, ...); no per-line or per-edge Python parsing loop.
- Each edge is packed into one int, (w << 32) | (u << 16) | v (valid
  because n <= 50000 < 2**16 and w < 2**62), so the sort is a plain
  C-implemented sort of ints instead of a tuple sort, and it orders by
  weight, then u, then v exactly as (w, u, v) tuples would.
- The weight shift is deferred until an edge is actually taken, so
  rejected edges cost only two masked shifts.
- The union-find loop is the only per-edge Python code, and it exits
  early once the tree is complete.

Weights are exact Python ints (up to 2**62 - 1 per edge, totals past
2**63), never floats. Loops and repeated edges are handled naturally:
a loop's endpoints are already in the same set, so it is never taken.
"""

import os
import sys


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if m == 0:
        return 0 if n == 1 else -1
    # nums = [n, m, u0, v0, w0, u1, v1, w1, ...]
    keys = [(w << 32) | (u << 16) | v
            for w, u, v in zip(nums[4::3], nums[2::3], nums[3::3])]
    keys.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for k in keys:
        u = (k >> 16) & 0xFFFF
        v = k & 0xFFFF
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        if u != v:
            if size[u] < size[v]:
                u, v = v, u
            parent[v] = u
            size[u] += size[v]
            total += k >> 32
            taken += 1
            if taken == need:
                break
    return total if taken == need else -1


def main():
    in_dir = "/input"
    out_dir = "/output"
    try:
        names = os.listdir(in_dir)
    except OSError:
        names = []
    in_name = None
    for name in names:
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is None:
        # Fallback: the brief's original channel (stdin/stdout).
        sys.stdout.write(str(solve(sys.stdin.buffer.read())) + "\n")
        return
    with open(os.path.join(in_dir, in_name), "rb") as f:
        data = f.read()
    ans = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, in_name[:-3] + ".out"), "w") as f:
        f.write(str(ans) + "\n")


if __name__ == "__main__":
    main()
