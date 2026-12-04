# Armstrong numbers in Miri

An Armstrong number, also called a narcissistic number or a pluperfect digital
invariant, is a number of k decimal digits that equals the sum of its digits
each raised to the k-th power: 153 = 1^3 + 5^3 + 3^3, and 9474 = 9^4 + 4^4 +
7^4 + 4^4. Write two functions:

- `is_armstrong(n)` returns whether `n` is an Armstrong number. Every single
  digit, 0 included, is one; a negative number is not.
- `armstrong_numbers_up_to(limit)` returns the Armstrong numbers from 0 to
  `limit` inclusive, in ascending order, and an empty list when `limit` is
  negative.

`is_armstrong` must be correct for every integer, including the 19-digit ones,
whose powers can add up to more than the largest integer: it may not overflow
on the way to its answer. It takes O(d^2) multiplications for a number of d
digits.

---

Solution: [`armstrong_numbers.mi`](armstrong_numbers.mi) · Tests: [`armstrong_numbers_test.mi`](armstrong_numbers_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
