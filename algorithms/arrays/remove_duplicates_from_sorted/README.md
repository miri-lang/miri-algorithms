# Remove duplicates from a sorted list in Miri

Write `remove_duplicates_from_sorted(items)`, which takes a list in ascending
order and returns its distinct elements, each once, still in ascending order.
This is also called deduplicating a sorted array.

- A list without duplicates comes back unchanged; a list of one repeated
  value comes back as that value alone.
- An empty list stays empty.

It works for any element type that can be compared. Use two pointers, one
reading the list and one marking the end of the distinct elements kept so
far, for O(n) time and a single working copy of the list. The list passed in
is left as it was.

---

Solution: [`remove_duplicates_from_sorted.mi`](remove_duplicates_from_sorted.mi) · Tests: [`remove_duplicates_from_sorted_test.mi`](remove_duplicates_from_sorted_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
