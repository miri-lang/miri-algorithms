# Missing number by exclusive or in Miri

Write the function that finds the one number missing from a list of distinct
numbers taken from the range 0 to n, where the list holds n of the n + 1
numbers. It is also called the missing number problem, solved here with
exclusive or rather than a sum.

- `missing_number(numbers)` takes a list of `int` and returns the missing
  number, an `int` from 0 to n, where n is the length of the list.
- The method exclusive-ors the indices 0 to n - 1, the value n, and every value
  in the list. Each number that is present appears twice and cancels, leaving
  the missing one.
- The empty list returns 0, the only number in the range 0 to 0.
- The numbers must be distinct and in the range; a repeat or an outside value
  is not checked and gives no answer.

No sum is taken, so the method cannot overflow on a long list, unlike the
method of subtracting the sum of the values from n * (n + 1) / 2.

The cost is O(n) time for n values and O(1) space beyond the list.

---

Solution: [`missing_number_by_xor.mi`](missing_number_by_xor.mi) · Tests: [`missing_number_by_xor_test.mi`](missing_number_by_xor_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
