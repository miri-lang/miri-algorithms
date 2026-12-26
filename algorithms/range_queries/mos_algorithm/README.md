# Mo's algorithm in Miri

Also called Mo's ordering of range queries. Given a list and many range
queries, write a function that answers all of them, in the order they were
asked, with the number of distinct values in each range. The queries are known
up front, so they can be reordered to share work: they are sorted by the block
their low end falls in, and then by their high end, and one window of positions
is moved from query to query.

Write `distinct_counts(items, queries)`, where `queries` is a list of
`RangeQuery` values, each with a `low` and a `high` field.

- Each query asks for the elements at positions `low` up to, not including,
  `high`. An empty range has zero distinct values.
- The answers are returned as a list in the same order as `queries`. An empty
  list of queries gives an empty list of answers.
- Every query must satisfy `0 <= low <= high <= length`, where `length` is the
  number of elements. Any other query stops the program.
- `items` is not changed.
- The cost is O(n sqrt(q)) for n elements and q queries.

The elements may be of any type that can be compared for equality and hashed,
such as `int` or `String`.

---

Solution: [`mos_algorithm.mi`](mos_algorithm.mi) · Tests: [`mos_algorithm_test.mi`](mos_algorithm_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
