# Counting longest increasing subsequences in Miri

Write `count_longest_increasing_subsequences(items)`, which returns the length
of a longest strictly increasing subsequence of a list and how many longest
subsequences there are. A subsequence is a choice of elements in their
original order, not necessarily next to each other, each greater than the one
before.

- Subsequences are chosen by position: `[1, 1]` has two subsequences of
  length one, one for each `1`. `[1, 2, 2]` has two longest subsequences of
  length two, `[1, 2]` taking either `2`.
- Equal elements do not extend one another: `[2, 2, 2]` has length 1 and
  count 3.
- The empty list has exactly one subsequence, the empty one, so it gives
  length 0 and count 1.
- The count can be exponential in the length of the list, so it is taken
  modulo 1000000007. The length is exact.
- It works for any element type that can be compared, numbers and strings
  alike, and leaves the list passed in as it was.
- Time O(n^2) comparisons and O(n) space for n elements.

---

Solution: [`count_longest_increasing_subsequences.mi`](count_longest_increasing_subsequences.mi) · Tests: [`count_longest_increasing_subsequences_test.mi`](count_longest_increasing_subsequences_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
