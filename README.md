# Minimum Spanning Tree Blitz

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/jiang16789-ai/repo-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/jiang16789-ai/repo-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum spanning tree total for graphs up to 50,000 vertices and
100,000 edges, in pure Python 3.13 with the standard library only.

Kruskal's algorithm with every edge packed into one integer — weight in the
high 62 bits, both endpoints in 16 bits each — so a single C-level sort orders
edges by weight. Union-find with path halving and union by size; loops skipped;
early exit once the tree is complete.

Reads `/input/<id>.in` (first line `n m`, then `m` lines `u v w`) and writes
the exact total weight to `/output/<id>.out`, or `-1` if disconnected.

Run: `python3 main.py`
