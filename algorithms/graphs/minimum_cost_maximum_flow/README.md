# Minimum-cost maximum flow in Miri

Minimum-cost maximum flow sends the most it can from a source vertex to a sink
vertex through a network of pipes, and among all the ways of doing so, picks
the one with the least total cost. Each pipe has a capacity, the most it can
carry, and a cost per unit of flow. It answers questions such as how to ship
the most goods through a supply network for the least money. The method used
here, successive shortest paths, sends flow along the cheapest path that still
has room, and cancels earlier flow where that makes the total cheaper.

The network is a list of `Pipe` values, each with the fields `upstream` and
`downstream` (the vertices the pipe joins, numbered from zero), `capacity`
(zero or more) and `cost` (per unit of flow; it may be negative provided the
network has no cycle of pipes that gets cheaper with each turn round it).

Write `min_cost_max_flow(pipes, source, sink, vertex_count)`. It returns a
`Flow` with two fields: `value`, the largest amount that can be sent from
`source` to `sink`, and `cost`, the least total cost of sending that amount.
Every vertex is below `vertex_count`. If no path leads from `source` to `sink`,
the flow is zero with zero cost. The source and the sink must be different
vertices; any other pair is an error. The list of pipes passed in is not
changed.

It runs in O(F V E) time in the worst case, where F is the largest flow, and
O(V + E) space.

---

Solution: [`minimum_cost_maximum_flow.mi`](minimum_cost_maximum_flow.mi) · Tests: [`minimum_cost_maximum_flow_test.mi`](minimum_cost_maximum_flow_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
