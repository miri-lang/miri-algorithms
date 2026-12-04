# Insert interval in Miri

Write a function that inserts an interval into a sorted list of disjoint
intervals and merges where needed, so that the list stays sorted and
disjoint.

An `Interval` is a struct with two integer fields, `start` and `finish`. It is
closed: it holds both end points and every integer between them, and `start`
is never greater than `finish`.

`insert_interval(intervals, addition)` takes intervals that are in ascending
order and pairwise disjoint, no two of them touching, and returns them with
`addition` inserted. Every interval that overlaps `addition`, or touches it at
an end point, is merged with it into one interval; an interval one apart from
it stays separate. Inserting into an empty list gives a list of `addition`
alone, and inserting an interval that is already covered returns the list
unchanged. The list passed in is left as it was.

The cost is O(n) time for n intervals, with no sorting.

---

Solution: [`insert_interval.mi`](insert_interval.mi) · Tests: [`insert_interval_test.mi`](insert_interval_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
