# Sort by key in Miri

Write `sort_by_key(items, key)`, which returns the elements of a list in
ascending order of a key, using a stable sort. The key is a function `key fn(T) K`
that gives each element a value of a type `K` whose values can be ordered with
`<`. Sorting by key is also called decorate-sort-undecorate: each element is
paired with its key, the pairs are sorted, and the elements are read back out.
The sort can be a stable merge sort over those pairs.

- `key` is called exactly once for each element, before any comparison. The
  sort compares the stored keys, so the number of calls to `key` is the length
  of the list, however many comparisons the sort makes. This matters when a key
  is expensive to compute.
- The key may be a different type from the elements. Numbers sorted by their
  decimal text come out as `10`, `100`, `9`, because `"10"`, `"100"` and `"9"`
  are ordered as text.
- The caller's list is left as it was; the sorted elements come back in a new
  list.
- The sort is stable: when two elements have equal keys, the one that came
  first in the input comes first in the output.
- The running time is O(n log n) comparisons of keys in every case, and n calls
  to `key`.
- An empty list and a single-element list are returned unchanged.

---

Solution: [`sort_by_key.mi`](sort_by_key.mi) · Tests: [`sort_by_key_test.mi`](sort_by_key_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
