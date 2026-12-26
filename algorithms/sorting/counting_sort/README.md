# Counting sort in Miri

Counting sort, also called distribution counting, sorts elements whose keys
are whole numbers in a small, known range by counting how many elements have
each key.

Write `counting_sort(items, key, low, high)`, which returns the elements of a
list in ascending order of `key(item)`, where `key` is a function from an
element to an `int` and every key lies in the range from `low` to `high`,
both included.

- The keys must lie in [`low`, `high`]. A key outside that range is an error,
  and so is a range where `low` is greater than `high`; the error names the
  first element whose key is out of range, or the empty range.
- The sort is stable: elements with equal keys keep the order they had in the
  input.
- `key` is called exactly once for each element.
- It works for any element type: numbers, records, strings, and so on.
- The caller's list is left as it was; the sorted elements come back in a new
  list.
- The running time is O(n + k) for n elements and k keys in the range, and the
  extra storage is O(n + k).
- An empty list is returned as an empty list.

---

Solution: [`counting_sort.mi`](counting_sort.mi) · Tests: [`counting_sort_test.mi`](counting_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
