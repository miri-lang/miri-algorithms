# Two single numbers in Miri

Write the function that finds the two values appearing once in a list when
every other value appears exactly twice. It is also called the single numbers
problem with two singles.

- `two_single_numbers(numbers)` takes a list of `int` and returns the two
  singles as a pair `(smaller, larger)`, in ascending order.
- The method: exclusive-or the whole list, which leaves the exclusive or of the
  two singles. Their lowest differing bit is a set bit of that result. Split the
  list by whether that bit is set; each single lands alone in one group, and
  every pair stays together. Exclusive-or each group to find its single.
- The lowest set bit is `difference & -difference`. The negation of the smallest
  `int` overflows, so the function writes it as a wrapping subtraction from zero.
- The two singles must differ, which they do by definition. The list must have
  exactly that shape; for any other list the pair is not checked.

The cost is O(n) time for n values and O(1) space beyond the list.

---

Solution: [`two_single_numbers.mi`](two_single_numbers.mi) · Tests: [`two_single_numbers_test.mi`](two_single_numbers_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
