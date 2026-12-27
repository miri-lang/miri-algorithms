# PageRank step on the GPU in Miri

PageRank, the link-analysis measure that ranks web pages by the pages that link
to them, is computed by power iteration: start from a distribution of rank over
the pages and repeat a step that moves the rank along the links until it stops
changing. Each step is independent for every page, so one step can run with one
GPU thread per page. Its inventors are Larry Page and Sergey Brin. Write it in
the Miri programming language, a statically typed, natively compiled programming
language with first-class GPU programming.

The task is one function, `page_rank_step`, that performs one step on the device
and returns the new ranks. It takes:

- `ranks`, one `f32` rank per vertex. The ranks should sum to 1.
- `offsets`, one `u32` entry more than there are vertices. The links into vertex
  `v` have their origins at `sources[offsets[v]]` up to, not including,
  `sources[offsets[v + 1]]`, so `offsets[0]` is 0 and the last entry is the
  number of links.
- `sources`, the origin vertex of every link, grouped by the vertex the link
  points to. Repeated links count again.
- `out_degrees`, one `u32` per vertex: the number of links leaving it.
- `damping`, the probability `d` that a surfer follows a link rather than
  jumping to a page at random, as an `f32`.

The new rank of a vertex `v` is `(1 - d) / n` plus `d` times the sum, over the
links into `v`, of the origin's rank divided by its out-degree, plus `d` times
the dangling share. A dangling vertex has no links leaving it; the ranks of all
dangling vertices are added together and shared out evenly, each vertex
receiving that total divided by `n`. Here `n` is the number of vertices.

Each new rank is computed by its own thread from the previous ranks, and the
result is a new array of the same length. The arguments are not changed. Every
source named in `sources` must have a positive out-degree, and a graph has at
least one vertex. With ranks that sum to 1 the result sums to 1 as well, up to
rounding. Repeating the step converges to the stationary ranks when the
damping is below 1.

The cost is O(vertices + edges) for each vertex's own links, and the dangling
total is found by each thread over the vertices, so the step is
O(vertices * (vertices + edges)) in all, spread over the threads. The space is
O(vertices + edges) for the graph and the two rank arrays.

---

Solution: [`device_page_rank_step.mi`](device_page_rank_step.mi) · Tests: [`device_page_rank_step_test.mi`](device_page_rank_step_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
