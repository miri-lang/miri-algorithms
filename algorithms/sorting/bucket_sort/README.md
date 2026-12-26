# Bucket sort in Miri

Bucket sort, also called bin sort, sorts numbers that are spread evenly over a
known range by dropping each one into a bucket chosen from its position in the
range, then sorting the buckets one by one. Its usual form, and the one here,
takes numbers in the half-open range from 0 up to, but not including, 1.

Write `bucket_sort(values)`, which returns the values of a list of `float` in
ascending order, using as many buckets as there are values.

- Every value must be at least 0 and below 1. A value outside that range is an
  error, and so is NaN, which is not a number at all; the error names the
  position of the first value refused.
- Value `i` goes into bucket `floor(value * n)` for a list of `n` values. Each
  bucket is sorted by insertion sort, so the buckets are small when the values
  are spread evenly.
- The sort is stable: equal values keep the order they had in the input. Among
  the values that compare equal, `0.0` and `-0.0` are such a pair.
- The caller's list is left as it was; the sorted values come back in a new
  list.
- The running time is O(n) on average for values spread evenly over the range,
  and O(n^2) in the worst case, when every value falls into one bucket.
- An empty list is returned as an empty list.

---

Solution: [`bucket_sort.mi`](bucket_sort.mi) · Tests: [`bucket_sort_test.mi`](bucket_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
