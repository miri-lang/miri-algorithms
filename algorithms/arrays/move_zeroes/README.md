# Move zeroes in Miri

Write `move_zeroes(items)`, which takes a list of integers and returns it with
every zero moved to the end, while the other elements keep their original
order: `0, 1, 0, 3, 12` becomes `1, 3, 12, 0, 0`.

- A list without zeros, or of zeros only, comes back unchanged.
- Negative numbers are not zeros and keep their places in the order.
- An empty list stays empty.

It takes one pass, O(n) time, and constant space beyond the returned list.
The list passed in is left as it was.

---

Solution: [`move_zeroes.mi`](move_zeroes.mi) · Tests: [`move_zeroes_test.mi`](move_zeroes_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
