# Hopcroft-Karp maximum bipartite matching in Miri

Hopcroft-Karp finds a maximum matching in a bipartite graph faster than adding
one edge at a time. Each round finds a whole set of shortest augmenting paths
at once, so the matching is complete after only O(sqrt V) rounds. It is the
standard algorithm for large matching problems, such as assigning tasks to
machines or finding the pairs in a sparse relation.

A bipartite graph has two sides, left and right, and every edge joins a left
vertex to a right one. A matching is a set of edges that share no vertex, and
a maximum matching has as many edges as possible. The graph is given as
`neighbours`: `neighbours[u]` lists the right vertices adjacent to left vertex
`u`. Left and right vertices are numbered from zero, so every entry is below
`right_count`. Repeated entries are the same edge.

Write `maximum_matching(neighbours, right_count)`. It returns a maximum
matching as a list of `MatchedPair` values, each with the fields `left` and
`right`, in ascending order of `left`. Every left vertex appears at most once,
and every right vertex at most once. The matching has as many pairs as the
largest possible. An empty graph gives an empty list. The neighbours passed in
are not changed.

It runs in O(E sqrt V) time and O(V + E) space.

---

Solution: [`hopcroft_karp.mi`](hopcroft_karp.mi) · Tests: [`hopcroft_karp_test.mi`](hopcroft_karp_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
