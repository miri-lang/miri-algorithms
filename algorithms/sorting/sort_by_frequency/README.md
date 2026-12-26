# Sort by frequency in Miri

Sorting by frequency, also called frequency sort, reorders a list so that
equal items sit together, the most frequent group first. Write
`sort_by_frequency(items)`, which returns every item of a list, grouped by how
often it occurs in the list, with the most frequent item first.

- Items that occur equally often come in the order of their first appearance
  in the input. For example, `["b", "a", "b", "a", "c"]` becomes
  `["b", "b", "a", "a", "c"]`: `b` and `a` both occur twice, and `b` appears
  first.
- Every occurrence is kept, so the result has the same items as the input, with
  the same counts.
- It works for any element type that can be compared for equality and hashed:
  numbers, strings, and types that define their own equality and hash.
- The items are not ordered by value; a group is placed by its count alone.
- The caller's list is left as it was; the result comes back in a new list.
- An empty list is returned unchanged, and so is a list whose items all differ.
- The sort takes O(n) time on average, one map lookup per item.

---

Solution: [`sort_by_frequency.mi`](sort_by_frequency.mi) · Tests: [`sort_by_frequency_test.mi`](sort_by_frequency_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
