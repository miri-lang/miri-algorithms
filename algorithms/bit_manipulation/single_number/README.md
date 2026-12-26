# Single number by exclusive or in Miri

Write the function that finds the one value appearing once in a list when every
other value appears exactly twice. The exclusive or of the whole list gives it,
which is why the method is called single number by exclusive or.

- `single_number(numbers)` takes a list of `int` and returns the value that
  appears once, as `Some(value)`.
- It returns `None` for an empty list.
- The list must have the shape described: every value other than the single one
  appears exactly twice, in any order. For any other shape the result is not the
  answer wanted; the function does not check.
- A value that is 0 can be the single one, and negative values are allowed.

The cost is O(n) time for n values and O(1) space beyond the list.

---

Solution: [`single_number.mi`](single_number.mi) · Tests: [`single_number_test.mi`](single_number_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
