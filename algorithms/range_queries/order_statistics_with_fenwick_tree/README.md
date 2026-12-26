# Order statistics with a Fenwick tree in Miri

Write `BoundedMultiset`, a multiset of integers from 0 to `size` - 1 that
answers how many held values lie below a bound and which value has a given
rank. It keeps one count per value in a Fenwick tree (also called a binary
indexed tree), so every operation takes logarithmic time. Values count from 0,
and a repeated value takes one rank for each copy.

- `BoundedMultiset(size)` creates an empty multiset of the values 0 to
  `size` - 1.
- `insert(value)` adds one copy of `value`, in O(log n).
- `remove(value)` removes one copy of `value` and returns `true`, or returns
  `false` when `value` is not held, in O(log n).
- `count_of(value)` returns how many copies of `value` are held, in O(log n).
- `count_less_than(bound)` returns how many held values are less than `bound`,
  in O(log n). The bound may be `size`, which counts every value.
- `kth_smallest(rank)` returns the value with the given rank, counting from 0,
  so rank 0 is the smallest held value. It returns `None` when `rank` is not
  below `length()`, in O(log n).
- `length()` returns the number of values held, counting repeats.

A value outside 0 to `size` - 1, or a bound outside 0 to `size`, stops the
program. The multiset starts empty, and `kth_smallest` of an empty multiset is
`None`.

---

Solution: [`order_statistics_with_fenwick_tree.mi`](order_statistics_with_fenwick_tree.mi) · Tests: [`order_statistics_with_fenwick_tree_test.mi`](order_statistics_with_fenwick_tree_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
