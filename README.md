[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/longd487/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/longd487/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# Minimum Spanning Tree Blitz — Fastest Solver

A fast exact MST solver in pure Python 3.13 (standard library only, no network).

`main.py` reads one graph from `/input/<id>.in` and writes the total weight of a
minimum spanning tree — or `-1` when the graph is not connected — to
`/output/<id>.out`. The input and output directories come from the
`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` environment variables when the
sandbox sets them, falling back to `/input` and `/output`.

Method: Kruskal's algorithm — sort the edges by weight, then union-find with
path halving and union by size. Input is parsed as bytes (`split` + `map(int, …)`)
and edges are sorted as `(weight, u, v)` tuples, so the hot paths stay in C.
Weights are exact Python integers (answers can exceed 2^63), loops and parallel
edges are handled, and a graph of one vertex answers `0`.

Run it with:

```sh
python3.13 main.py
```

Bounty: [Minimum Spanning Tree Blitz — Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

<sub>Entered on make.fun — Minimum Spanning Tree Blitz: Fastest Solver Wins.</sub>
