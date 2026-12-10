# Bipartite matching in Miri

A bipartite graph has two sides, left and right, and every edge joins a left
vertex to a right one. A matching is a set of edges that share no vertex, and a
maximum matching has as many edges as possible. Matching is the classic way to
pair workers with jobs, students with projects, or buyers with sellers when
each may take part in at most one pairing. Kuhn's algorithm, also called the
augmenting-path method, finds a maximum matching by trying to add one left
vertex at a time.

The graph is given as `neighbours`: `neighbours[u]` lists the right vertices
adjacent to left vertex `u`. Left and right vertices are numbered from zero,
so every entry is below `right_count`. Repeated entries are the same edge.

Write `maximum_matching(neighbours, right_count)`. It returns a maximum
matching as a list of `MatchedPair` values, each with the fields `left` and
`right`, in ascending order of `left`. Every left vertex appears at most once,
and every right vertex at most once. The matching has as many pairs as the
largest possible. An empty graph gives an empty list. The neighbours passed in
are not changed.

It runs in O(V E) time and O(V + E) space.

---

Solution: [`bipartite_matching.mi`](bipartite_matching.mi) · Tests: [`bipartite_matching_test.mi`](bipartite_matching_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
