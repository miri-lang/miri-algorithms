# Gnome sort in Miri

Write `gnome_sort(items)`, which returns the elements of a list in ascending
order using gnome sort. Also called stupid sort. A single cursor walks the
list: when the element at the cursor is in order with the one before it, the
cursor moves forward; when it is not, the two are swapped and the cursor steps
back to check the element that moved.

- It works for any element type that can be compared with `<` and `>`:
  numbers, strings, and types that define their own ordering.
- The caller's list is left as it was; the sorted elements come back in a new
  list.
- The sort is stable: elements that compare equal keep their relative order.
- The running time is O(n^2) in the worst case, and O(n) when the input is
  already sorted.
- An empty list and a single-element list are returned unchanged.

---

Solution: [`gnome_sort.mi`](gnome_sort.mi) · Tests: [`gnome_sort_test.mi`](gnome_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
