# Magic square in Miri

Write `magic_square(order)`, which returns a magic square of the given order
as a list of rows: an `order`-by-`order` square holding each of the numbers 1
to `order` times `order` exactly once, so that every row, every column and
both diagonals add up to the same total, `order` times (`order` times
`order` plus 1) divided by 2. The square is built by the Siamese method,
also called de la Loubère's method, which applies to odd orders:

- 1 goes in the middle column of the top row.
- Each following number goes one row up and one column to the right, where
  the top row wraps to the bottom row and the rightmost column wraps to the
  leftmost.
- When that cell already holds a number, the next number goes directly below
  the one before it instead.

For `order` 3 the answer is the rows [8, 1, 6], [3, 5, 7] and [4, 9, 2].

- The order must be odd and positive. An even order, or an order below 1, has
  no square built this way, and the answer is `None`.
- The order 1 square is the single number 1.

The cost is O(order²): each cell is written once.

---

Solution: [`magic_square.mi`](magic_square.mi) · Tests: [`magic_square_test.mi`](magic_square_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
