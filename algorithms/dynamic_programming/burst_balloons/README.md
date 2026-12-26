# Burst balloons in Miri

Write `burst_balloons(values)`, which finds the most coins that can be won by
bursting every balloon in a row, and an order that wins them. The problem is
also called the balloon burst problem, a classic interval dynamic programme.

- Balloon i (counting from 0) carries the number `values[i]`. Bursting it
  earns its number times the numbers of its two neighbours at that moment; a
  balloon with no neighbour on a side counts that side as 1.
- Return a `Bursting` holding the most coins, `coins`, and the order that earns
  them, `order`: the positions of the balloons, each burst exactly once, in
  the sequence they are burst.
- Each number must be zero or more; a negative number stops the program.
- With no balloons the result is 0 coins and an empty order.
- Of several orders that earn the most, choose the one whose last balloon
  comes earliest in the row, and the same inside each part.
- Every total must fit in an `int`.
- Use dynamic programming over the balloons strictly between two positions,
  in O(n^3) time and O(n^2) space.
- The list passed in is left as it was.

---

Solution: [`burst_balloons.mi`](burst_balloons.mi) · Tests: [`burst_balloons_test.mi`](burst_balloons_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
