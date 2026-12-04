# Paint house in Miri

A row of n houses is to be painted, each in one of k colours, and
`costs[i][c]` is the price of painting house i in colour c. No two
neighbouring houses may share a colour. Write two functions, for a problem
also known as the k-colour house painting problem:

- `minimum_painting_cost(costs)` returns the smallest total price of a
  painting with no two neighbours alike.
- `cheapest_painting(costs)` returns such a painting itself, the colour of
  each house in order. Of several cheapest paintings, the last house takes
  the lowest colour that reaches the cheapest total, and each house before it
  the colour, other than its neighbour's after it, with the cheapest total up
  to it, the lowest colour among equal totals.

Both return `None` when no painting is allowed: there are houses but no
colour, or more than one house but only one colour. No house costs nothing
and is painted by the empty list. Every row of `costs` has the same length;
prices may be zero or negative, and every partial total must fit in an `int`.

Use O(n * k) time, not O(n * k^2). The cost alone must use O(k) extra space,
keeping only the totals for the house before; the painting may keep O(n)
more. The table passed in is left as it was.

---

Solution: [`paint_house.mi`](paint_house.mi) · Tests: [`paint_house_test.mi`](paint_house_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
