# Median of two sorted lists in Miri

Write `median_of_two_sorted_lists(first, second)`, which returns the median of
all the integers in two lists that are each in ascending order, as if they had
been merged into one sorted list, but without merging them. Binary search for
the place to cut the shorter list: the cut in the shorter list fixes the cut
in the longer one, since together they must hold the lower half of all the
elements.

- The median of an odd number of elements is the middle one; of an even
  number, the mean of the two middle ones. The result is a `float`, so the
  median of `[1, 2]` and `[3, 4]` is 2.5.
- Either list may be empty; when both are, there is no median and the answer
  is `None`.
- The lists may differ in length, overlap, or hold repeated and negative
  values; repeated values count once each.
- The lists passed in are left as they were.

The cost is O(log min(m, n)) for lists of m and n elements, with constant
extra space.

---

Solution: [`median_of_two_sorted_lists.mi`](median_of_two_sorted_lists.mi) · Tests: [`median_of_two_sorted_lists_test.mi`](median_of_two_sorted_lists_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
