# Longest consecutive sequence in Miri

Write `longest_consecutive_sequence(items)`, which takes a list of integers in
any order and returns the longest run of consecutive integers that all occur
in it, in ascending order. For `[100, 4, 200, 1, 3, 2]` the answer is
`[1, 2, 3, 4]`. The problem is also known as the longest consecutive
elements sequence.

A number that occurs more than once counts once. An empty list gives an empty
run, and a list with no two consecutive numbers gives a run of one. When
several runs are equally long, return the one whose smallest number appears
first in the list. Every number lies strictly between the smallest and the
largest `int`. The function must run in O(n) time on average, so it cannot
sort the list. The list passed in is left as it was.

---

Solution: [`longest_consecutive_sequence.mi`](longest_consecutive_sequence.mi) · Tests: [`longest_consecutive_sequence_test.mi`](longest_consecutive_sequence_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
