# Median of a stream in Miri

Write `MedianOfStream`, which takes integers one at a time and can report the
median of all the numbers taken so far at any moment. Also called the running
median or the median of a data stream; the classic solution keeps two heaps.

- `add(value)` takes the next number, in O(log n).
- `median()` returns the median of the numbers taken so far, in O(1): the
  middle number when the count is odd, the mean of the two middle numbers when
  it is even, as a `float`. Before the first number it returns `None`.
- `length()` reports how many numbers have been taken.

Numbers may repeat and may be negative; each one counts once each time it is
added. The mean of the two middle numbers must not overflow, even when both
are near the largest integer.

---

Solution: [`median_of_stream.mi`](median_of_stream.mi) · Tests: [`median_of_stream_test.mi`](median_of_stream_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
