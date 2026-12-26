# Pascal's triangle in Miri

Write the rows of Pascal's triangle, also called the binomial triangle. Row
`n` lists the binomial coefficients C(n, 0) up to C(n, n), the number of ways
to choose `k` things out of `n`. Row 0 is `[1]`, and every other entry is the
sum of the two entries above it in the row before, with the ends always 1.

- `pascal_triangle(rows)` returns the first `rows` rows, so row `n` of the
  result has `n + 1` entries. Zero rows give an empty triangle.
- `pascal_row(n)` returns row `n` alone, without keeping the rows before it.
- `rows` and `n` must not be negative.
- Both answers are optional: they are `None` when an entry does not fit in an
  `int`. Every entry is checked before it is stored, so no overflow happens on
  the way. Row 66 is the largest row whose entries all fit, with the middle
  entry 7219428434016265740; row 67 is refused, and so is any triangle that
  reaches it.

Building the first `n` rows takes O(n²) additions. A single row needs only
O(n) space, the one list it is built in.

---

Solution: [`pascal_triangle.mi`](pascal_triangle.mi) · Tests: [`pascal_triangle_test.mi`](pascal_triangle_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
