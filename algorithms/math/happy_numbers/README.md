# Happy numbers in Miri

Replace a positive number by the sum of the squares of its decimal digits, and
repeat. If this reaches 1 the number is happy; otherwise it falls into a cycle
that never holds 1 and the number is unhappy, or sad. 19 is happy: 19, 82, 68,
100, 1. Write two functions:

- `is_happy(n)` returns whether `n` is a happy number. Zero and negative
  numbers are not happy.
- `happy_numbers_up_to(limit)` returns the happy numbers from 1 to `limit`
  inclusive, in ascending order, and an empty list when `limit` is less than 1.

`is_happy` must detect the cycle in constant extra space, without remembering
the numbers it has passed, and be correct for every integer: the first step
brings even the largest one down to a few hundred.

---

Solution: [`happy_numbers.mi`](happy_numbers.mi) · Tests: [`happy_numbers_test.mi`](happy_numbers_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
