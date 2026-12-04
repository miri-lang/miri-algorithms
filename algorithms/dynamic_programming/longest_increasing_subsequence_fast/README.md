# Longest increasing subsequence in O(n log n) in Miri

Write `longest_increasing_subsequence(items)`, which returns a longest
strictly increasing subsequence of a list (the LIS) in O(n log n) time, the
method sometimes called patience sorting: elements of the list in their
original order, not necessarily next to each other, each greater than the one
before.

- Return the subsequence itself; its length is the length of the answer.
  When several subsequences are equally long, return any one of them.
- Equal elements do not increase: `[1, 2, 2, 3]` gives `[1, 2, 3]`.
- An empty list gives an empty list.
- It works for any element type that can be compared, numbers and strings
  alike, and leaves the list passed in as it was.
- Keep, for every length, the smallest element that can end an increasing
  subsequence of that length, find where each new element belongs with a
  binary search, and link each element to the one before it so the
  subsequence can be read back: O(n log n) comparisons and O(n) space.

---

Solution: [`longest_increasing_subsequence_fast.mi`](longest_increasing_subsequence_fast.mi) · Tests: [`longest_increasing_subsequence_fast_test.mi`](longest_increasing_subsequence_fast_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
