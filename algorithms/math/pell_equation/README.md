# Pell's equation in Miri

Solve Pell's equation, x² - n·y² = 1, for a whole number `n` that is not a
perfect square. Its smallest solution with y above 0 is the fundamental
solution, and every other solution is a power of it. Write two functions.

- `fundamental_solution(n)` returns the fundamental solution `(x, y)` of
  x² - n·y² = 1 as a pair, found from the continued fraction of the square root
  of `n`, or `None` when `n` is a perfect square, zero and one included. For
  example, n = 61 gives x = 1766319049 and y = 226153980.
- `solution_power(base, n, power)` returns the solution `(x, y)` given by
  `(x + y·√n)` raised to the power `power`, where `base` is a solution and
  `power` is at least 1. Power 1 gives `base` back.

A negative `n` stops the program, and so does a `power` below 1. The solution
must fit in an `int`, since the fundamental solution grows very quickly with
`n` (the one for 109 already has 15 digits): a solution that does not fit stops
the program. Arithmetic on the convergents must not overflow before the
solution is found, so it is done in a wider integer.

The cost required is O(sqrt(n)) steps of the continued fraction in the worst
case, which is its period, and O(power) multiplications for the composition.

---

Solution: [`pell_equation.mi`](pell_equation.mi) · Tests: [`pell_equation_test.mi`](pell_equation_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
