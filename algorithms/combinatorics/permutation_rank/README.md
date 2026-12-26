# Permutation rank in Miri

Write `permutation_rank(permutation)` and `permutation_unrank(length, rank)`.
The permutations of the values 0 to n − 1 are numbered in lexicographic
order, the order of a dictionary: the identity 0, 1, …, n − 1 has rank 0 and
the reversal has rank n! − 1. The rank of a permutation is its number in that
order, and unranking gives the permutation with a given number. Compute both
through the factorial number system, also called the Lehmer code: digit i of a
permutation counts the later values smaller than the value at position i, and
that digit has weight (n − 1 − i)!.

- `permutation_rank` returns the rank as an optional integer. It is `None`
  when the list is not a permutation of 0 to n − 1 (a value repeated, missing
  or out of range), and when it has more than 20 items.
- `permutation_unrank` returns the permutation of 0 to `length` − 1 with the
  given rank, as an optional list. It is `None` when `length` is negative or
  greater than 20, and when `rank` is not between 0 and `length`! − 1.
- The empty list has rank 0, and rank 0 unranks to the empty list.
- 20! − 1 is the largest rank that fits in an `int`, so 20 items are the most
  whose ranks all fit.
- Neither function changes the list it is given.

The cost is O(n²) time for one permutation and O(n) space.

---

Solution: [`permutation_rank.mi`](permutation_rank.mi) · Tests: [`permutation_rank_test.mi`](permutation_rank_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
