# Three-way quicksort in Miri

Three-way quicksort, also called Dijkstra's three-way partition or the
Dutch national flag sort, is quicksort with a partition that splits a range
into three parts in one pass: elements less than the pivot, elements equal to
it, and elements greater than it. Only the less and the greater parts are
sorted further.

Write `three_way_quick_sort(items)`, which returns the elements of a list in
ascending order using three-way quicksort. The pivot for each range is its
middle element.

- It works for any element type that can be compared with `<` and `>`:
  numbers, strings, and so on.
- The caller's list is left as it was; the sorted elements come back in a new
  list.
- A list with many repeated values is cheap: every element equal to the pivot
  is settled by the one pass, so a list with only a few distinct values costs
  about O(n log d) on average, where d is the number of distinct values.
- The sort takes O(n log n) comparisons on average and O(n^2) in the worst
  case.
- The sort is not stable: elements that compare equal may leave their original
  order.
- An empty list and a single-element list are returned unchanged.

---

Solution: [`three_way_quick_sort.mi`](three_way_quick_sort.mi) · Tests: [`three_way_quick_sort_test.mi`](three_way_quick_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
