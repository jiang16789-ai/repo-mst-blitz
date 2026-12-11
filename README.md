# Minimum Spanning Tree Blitz

[![make.fun](https://make.fun/badge.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact MST total for graphs up to 50,000 vertices and 100,000 edges, pure
Python 3.13 standard library.

Kruskal's algorithm with every edge packed into one integer — weight in the
high 62 bits, both endpoints in 16 bits each — so a single C-level sort orders
edges by weight. Union-find with path halving and union by size; loops skipped;
early exit once the tree is complete.

Reads `/input/<id>.in` (first line `n m`, then `m` lines `u v w`) and writes
the exact total weight to `/output/<id>.out`, or `-1` if disconnected.
