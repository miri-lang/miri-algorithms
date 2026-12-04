# Fibonacci numbers by fast doubling in Miri

Write `fibonacci(n)`, which returns the `n`-th number of the Fibonacci
sequence 0, 1, 1, 2, 3, 5, 8, 13, …, where F(0) = 0, F(1) = 1 and every
later number is the sum of the two before it. Use the fast doubling method,
which works out the numbers at 2k and 2k + 1 from the two at k and k + 1:

- F(2k) = F(k) · (2 · F(k + 1) − F(k))
- F(2k + 1) = F(k)² + F(k + 1)²

so that the cost is O(log n) multiplications rather than O(n) additions.

`n` must not be negative. Also provide the constant `LARGEST_FIBONACCI_INDEX`,
the largest `n` whose Fibonacci number fits in an `int` (it is 92), and make
sure that `fibonacci(92)` is answered: no intermediate value may overflow
along the way, including a Fibonacci number past the one asked for. A larger
`n` overflows and stops the program.

---

Solution: [`fibonacci_fast_doubling.mi`](fibonacci_fast_doubling.mi) · Tests: [`fibonacci_fast_doubling_test.mi`](fibonacci_fast_doubling_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
