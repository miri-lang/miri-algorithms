# Factorial in Miri

Write `factorial(n)`, which returns n! = 1 · 2 · … · n, the number of ways
to put `n` distinct things in order. By convention 0! = 1. `n` must not be
negative.

The factorial grows quickly, and an integer overflow stops the program. Also
provide the constant `LARGEST_FACTORIAL_ARGUMENT`, the largest `n` whose
factorial fits in an `int` (it is 20, with 20! = 2432902008176640000), and
state in the function's contract that a larger `n` overflows.

The cost is O(n) multiplications and constant extra space.

---

Solution: [`factorial.mi`](factorial.mi) · Tests: [`factorial_test.mi`](factorial_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
