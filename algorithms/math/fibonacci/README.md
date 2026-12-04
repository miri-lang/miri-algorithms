# Fibonacci numbers in Miri

Write `fibonacci(n)`, which returns the `n`-th number of the Fibonacci
sequence 0, 1, 1, 2, 3, 5, 8, 13, …, where F(0) = 0, F(1) = 1 and every
later number is the sum of the two before it. Compute it iteratively, keeping
only the last two numbers: no recursion and no table of earlier values.

`n` must not be negative. Also provide the constant `LARGEST_FIBONACCI_INDEX`,
the largest `n` whose Fibonacci number fits in an `int` (it is 92), and make
sure that `fibonacci(92)` is answered: the computation must not overflow by
working out a number past the one asked for. A larger `n` overflows and stops
the program.

The cost is O(n) additions and constant extra space.

---

Solution: [`fibonacci.mi`](fibonacci.mi) · Tests: [`fibonacci_test.mi`](fibonacci_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
