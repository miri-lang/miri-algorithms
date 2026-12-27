# Parallel map in Miri

A parallel map applies one function to every element of a list and returns
the list of results, with the same length and the same order. It is also
called an element-wise transform, and it is the most basic data-parallel
operation: each output element depends on exactly one input element. Write it
in the Miri programming language, a statically typed, natively compiled
programming language with first-class GPU programming.

Write two functions over lists:

- `map_in_parallel(items, transform)` returns a list whose element `i` is
  `transform(items[i])`. The input and the output may have different element
  types, so a list of integers can become a list of strings. The result has
  the length of `items`; an empty list maps to an empty list. `transform` is
  called once for each element, and the caller's list is left as it was.
- `zip_with_in_parallel(left, right, combine)` returns a list whose element
  `i` is `combine(left[i], right[i])`. Two lists of different lengths are an
  error, since the extra elements would have no partner. Two empty lists zip to
  an empty list.

The element-wise passes are independent of one another: no output element
reads another output element, and each one writes only its own slot. Every
pass can therefore run at the same time, which is why the transform is written
as a `forall` loop over the indices rather than as a sequential loop.

---

Solution: [`map_in_parallel.mi`](map_in_parallel.mi) · Tests: [`map_in_parallel_test.mi`](map_in_parallel_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
