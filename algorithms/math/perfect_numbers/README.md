# Perfect numbers in Miri

A perfect number equals the sum of its proper divisors, the positive divisors
smaller than itself: 6 = 1 + 2 + 3 and 28 = 1 + 2 + 4 + 7 + 14. Write two
functions:

- `is_perfect(n)` returns whether `n` is perfect. It must be correct for
  every `int`, with no intermediate value overflowing; zero and negative
  numbers are not perfect. Test the one number through its prime
  factorisation, found by trial division: O(sqrt(n)) divisions in the worst
  case and constant extra space.
- `perfect_numbers_up_to(limit)` returns every perfect number not greater
  than `limit`, in ascending order, by a sieve of proper-divisor sums in
  O(n log n) additions and O(n) space. A limit below 6 gives an empty list.

---

Solution: [`perfect_numbers.mi`](perfect_numbers.mi) · Tests: [`perfect_numbers_test.mi`](perfect_numbers_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
