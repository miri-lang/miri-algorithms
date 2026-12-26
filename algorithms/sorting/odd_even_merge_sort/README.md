# Odd-even merge sort in Miri

Odd-even merge sort, due to Ken Batcher, is a sorting network: the
compare-exchange steps it performs depend only on the length of the list, never
on the values in it. Write `odd_even_merge_sort(items)`, which returns the
elements of a list in ascending order using that network, and
`odd_even_merge_network(length)`, which returns the network itself as a list of
comparators `(i, j)` in the order they are applied. A comparator leaves the
smaller of its two elements at position `i` and the larger at `j`, and every
comparator has `i` below `j`. This is Batcher's merging network, not the
brick-by-brick odd-even transposition sort.

- The length must be a power of two. For any other length, the sort and the
  network return an error. Lengths 0 and 1 are already sorted, and their
  network is empty.
- The elements can be of any type that can be compared with `<`.
- The caller's list is left as it was; the sorted elements come back in a new
  list.
- The network is smaller than the bitonic network of the same length: five
  comparators for four elements, nineteen for eight, and sixty-three for
  sixteen.
- The sort is not stable: elements that compare equal may leave their original
  order.
- By the zero-one principle, a network sorts every list of its length if it
  sorts every list of zeros and ones of that length. The tests check all of
  them for lengths up to sixteen.

---

Solution: [`odd_even_merge_sort.mi`](odd_even_merge_sort.mi) · Tests: [`odd_even_merge_sort_test.mi`](odd_even_merge_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
