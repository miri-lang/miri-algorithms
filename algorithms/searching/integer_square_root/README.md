# Integer square root in Miri

Write `integer_square_root(n)`, which returns the largest integer whose
square is at most `n`: the square root of `n` rounded down, so 16 gives 4 and
17 gives 4 as well. `n` must not be negative, and a negative argument is
refused when the function is called.

Find the root by binary search on the answer, in O(log n) steps, using
integer arithmetic only: no floating-point square root. It must be exact for
every non-negative `int`, including the largest, without overflowing while
squaring a candidate.

---

Solution: [`integer_square_root.mi`](integer_square_root.mi) · Tests: [`integer_square_root_test.mi`](integer_square_root_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
