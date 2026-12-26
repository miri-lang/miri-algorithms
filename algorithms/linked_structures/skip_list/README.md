# Skip list in Miri

A skip list is a sorted set that finds a value in about logarithmic time
without a tree. It keeps its elements in ascending order on the bottom level,
and each element is also copied up a random number of levels, so that the
sparse levels above act as express lanes. Search moves right along a level
while the next element is still below the value sought, then drops down a
level. The idea is due to William Pugh, who published it in 1990.

Write `SkipSet<T>`, a set of values of any type that can be compared with `<`
and tested for equality, each value kept once. The set takes a random source
when it is created. A random source is any object with a method
`next_below(bound)` that returns a whole number from 0 up to `bound - 1`. The
set draws the height of every new element from it, so the same source always
builds the same structure. The set never reads the clock or any other
ambient source of randomness.

- `SkipSet(random)` creates an empty set that draws heights from `random`.
- `insert(value)` adds a value and answers `true`, or answers `false` and
  changes nothing when an equal value is already held.
- `remove(value)` takes an equal value out and answers `true`, or answers
  `false` and changes nothing when none is held.
- `contains(value)` answers whether an equal value is held.
- `to_list()` returns the values in ascending order.
- `length()` and `is_empty()` report how many values the set holds.

`insert`, `remove` and `contains` take O(log n) expected time, and `to_list`
takes time proportional to the number of values. Any random source that always
answers the same way must still give correct answers, only more slowly.

---

Solution: [`skip_list.mi`](skip_list.mi) · Tests: [`skip_list_test.mi`](skip_list_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
