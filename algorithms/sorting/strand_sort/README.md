# Strand sort in Miri

Strand sort, also called play-sort, sorts a list by pulling runs out of what is
left and merging each one into the result. Write `strand_sort(items)`, which
returns the elements of a list in ascending order using it, and the helper
`split_strand(items)`, which returns the first strand of a list and the items
it leaves behind.

A strand is a non-decreasing subsequence, found in one pass over the remaining
items: the first item is kept, and each later item is kept when it is not
smaller than the last item kept. The other items stay in their order for the
next strand. Each strand is merged into the sorted result before the next one
is taken out.

- It works for any element type that can be compared with `<`: numbers,
  strings, and types that define their own ordering.
- The caller's list is left as it was; the sorted elements come back in a new
  list.
- The sort is stable: when two elements compare equal, the one that came first
  in the input comes first in the output.
- A list that is already in order is a single strand, so it costs one pass and
  one merge. A reversed list is worst: every strand holds one element, and the
  sort takes O(n²) time.
- An empty list and a single-element list are returned unchanged.

---

Solution: [`strand_sort.mi`](strand_sort.mi) · Tests: [`strand_sort_test.mi`](strand_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
