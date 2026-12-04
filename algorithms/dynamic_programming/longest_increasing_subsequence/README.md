# Longest increasing subsequence in Miri

Write `longest_increasing_subsequence(items)`, which returns a longest
strictly increasing subsequence of a list, also called the LIS: elements of
the list in their original order, not necessarily next to each other, each
greater than the one before.

- Return the subsequence itself; its length is the length of the answer.
  When several subsequences are equally long, return any one of them.
- Equal elements do not increase: `[1, 2, 2, 3]` gives `[1, 2, 3]`.
- An empty list gives an empty list.
- It works for any element type that can be compared, numbers and strings
  alike, and leaves the list passed in as it was.
- Use the quadratic dynamic program: O(n^2) comparisons, keeping one length
  and one link to the previous element per position, O(n) space, and follow
  the links to recover the subsequence.

---

Solution: [`longest_increasing_subsequence.mi`](longest_increasing_subsequence.mi) · Tests: [`longest_increasing_subsequence_test.mi`](longest_increasing_subsequence_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
