# Fibonacci numbers by matrix exponentiation in Miri

Write `fibonacci(n)`, which returns the `n`-th number of the Fibonacci
sequence 0, 1, 1, 2, 3, 5, 8, 13, …, where F(0) = 0, F(1) = 1 and every
later number is the sum of the two before it. Use matrix exponentiation: the
k-th power of the matrix [[1, 1], [1, 0]] holds F(k + 1), F(k), F(k) and
F(k − 1), and exponentiation by squaring reaches it with O(log n) matrix
products. Represent the matrix as a small type of its own, and provide the
`product` of two matrices beside `fibonacci`.

`n` must not be negative. Also provide the constant `LARGEST_FIBONACCI_INDEX`,
the largest `n` whose Fibonacci number fits in an `int` (it is 92), and make
sure that `fibonacci(92)` is answered: no intermediate value may overflow
along the way, including a Fibonacci number past the one asked for. A larger
`n` overflows and stops the program.

---

Solution: [`fibonacci_matrix.mi`](fibonacci_matrix.mi) · Tests: [`fibonacci_matrix_test.mi`](fibonacci_matrix_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
