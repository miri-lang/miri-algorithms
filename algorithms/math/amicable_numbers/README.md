# Amicable numbers in Miri

Two different numbers are amicable, an amicable pair, when each one equals
the sum of the other's proper divisors, the positive divisors smaller than
itself: the proper divisors of 220 add up to 284, and those of 284 add up to
220.

Write `amicable_pairs_up_to(limit)`, which returns every amicable pair whose
larger member is not greater than `limit`, ordered by the smaller member. A
pair is a value with a `smaller` and a `larger` member. A limit below 284,
zero and negative limits included, gives an empty list. A perfect number,
whose proper divisors add up to itself, is not paired with itself.

Compute the proper-divisor sums of all the numbers up to the limit with a
sieve, in O(n log n) additions and O(n) space; the limit is bounded by
memory, not by overflow.

---

Solution: [`amicable_numbers.mi`](amicable_numbers.mi) · Tests: [`amicable_numbers_test.mi`](amicable_numbers_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
