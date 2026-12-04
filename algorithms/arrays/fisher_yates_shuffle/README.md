# Fisher-Yates shuffle in Miri

Write `fisher_yates_shuffle(items, random_below)`, which returns the elements
of a list in a uniformly random order: every one of the n! orders must be
equally likely. The algorithm is also called the Knuth shuffle.

The source of randomness is a function passed in by the caller:
`random_below(bound)` returns an integer from 0 to `bound - 1`. The shuffle
asks it for exactly `n - 1` numbers, with the bounds n, n - 1, ..., 2 in that
order, and is uniform whenever the source is. Passing the source in lets a
caller choose the generator and lets a test script the draws, so a shuffle is
repeatable under test. An empty list and a list of one element need no draws.
The function works for any element type, runs in O(n) time and uses no extra
space beyond the returned list. The list passed in is left as it was.

---

Solution: [`fisher_yates_shuffle.mi`](fisher_yates_shuffle.mi) · Tests: [`fisher_yates_shuffle_test.mi`](fisher_yates_shuffle_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
