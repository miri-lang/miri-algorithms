# Merge intervals in Miri

Write a function that merges overlapping intervals, a task also known as
interval union.

An `Interval` is a struct with two integer fields, `start` and `finish`. It is
closed: it holds both end points and every integer between them, and `start`
is never greater than `finish`.

`merge_intervals(intervals)` returns the union of the intervals as a list of
disjoint intervals in ascending order. Two intervals that overlap, or that
touch at an end point (`[1, 4]` and `[4, 5]`), become one interval; two that
are one apart (`[1, 4]` and `[5, 6]`) stay separate. The input may be in any
order and may hold duplicates; an empty list gives an empty list. The list
passed in is left as it was.

The cost is O(n log n) time for n intervals and O(n) extra space.

---

Solution: [`merge_intervals.mi`](merge_intervals.mi) · Tests: [`merge_intervals_test.mi`](merge_intervals_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
