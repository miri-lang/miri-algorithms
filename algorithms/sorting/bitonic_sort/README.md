# Bitonic sort in Miri

Bitonic sort, due to Ken Batcher, is a sorting network: the compare-exchange
steps it performs depend only on the length of the list, never on the values
in it. Write `bitonic_sort(items)`, which returns the elements of a list in
ascending order using that network, and `bitonic_network(length)`, which
returns the network itself as a list of comparators `(i, j)` in the order they
are applied. A comparator leaves the smaller of its two elements at position
`i` and the larger at `j`. A comparator whose first position is the greater
one sorts that pair downward.

- The length must be a power of two. For any other length, `bitonic_sort` and
  `bitonic_network` return an error. Lengths 0 and 1 are already sorted, and
  their network is empty.
- The elements can be of any type that can be compared with `<`.
- The caller's list is left as it was; the sorted elements come back in a new
  list.
- A network for `n` elements has `n / 2 * log2(n) * (log2(n) + 1) / 2`
  comparators, so the sort costs O(n log² n) comparisons whatever the input
  order.
- The sort is not stable: elements that compare equal may leave their original
  order.
- By the zero-one principle, a network sorts every list of its length if it
  sorts every list of zeros and ones of that length. The tests check all of
  them for lengths up to sixteen.

---

Solution: [`bitonic_sort.mi`](bitonic_sort.mi) · Tests: [`bitonic_sort_test.mi`](bitonic_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
