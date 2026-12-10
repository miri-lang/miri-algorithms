# Ackermann function in Miri

Write `ackermann(m, n)`, which computes the Ackermann function (in the
two-argument form often credited to Ackermann and Péter):

- A(0, n) = n + 1
- A(m, 0) = A(m - 1, 1) for m > 0
- A(m, n) = A(m - 1, A(m, n - 1)) for m > 0 and n > 0

Requirements:

- Compute it by recursion on these rules, keeping a memo of the values found,
  so that no pair (m, n) with m > 0 is evaluated twice in one call.
- Both arguments must be zero or more; a negative argument stops the program
  with a message.
- The function grows so fast that only small arguments can be computed: every
  n for m up to 2, n up to 13 for m = 3 (A(3, 13) = 65533), and A(4, 0) = 13
  and A(4, 1) = 65533. Reaching those requires recursion tens of thousands of
  calls deep.

---

Solution: [`ackermann.mi`](ackermann.mi) · Tests: [`ackermann_test.mi`](ackermann_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
