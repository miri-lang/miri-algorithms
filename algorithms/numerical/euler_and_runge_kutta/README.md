# Euler and Runge-Kutta methods in Miri

Euler's method and the Runge-Kutta methods solve an initial value problem for an
ordinary differential equation: given the rate of change `y' = f(t, y)` and the
value `y0` at a starting time `t0`, they find the value `y(t1)` at a later time.
Euler's method is the simplest; the classical Runge-Kutta method, also called RK4,
is the fourth-order method most often used in practice.

Write two functions with the same arguments. `f` is a closure `fn(float, float) float`
giving `f(t, y)`:

- `euler(f, start, initial, end, steps)` returns the value at `end` by Euler's
  method. It follows the slope at the start of each step. Its error is of order
  `1 / steps`, so halving the step roughly halves the error.
- `runge_kutta(f, start, initial, end, steps)` returns the value at `end` by the
  classical Runge-Kutta method. Each step takes four slopes and averages them
  with weights 1, 2, 2 and 1. Its error is of order `1 / steps^4`, so halving the
  step cuts the error by about 16.

The interval is cut into `steps` equal steps of length `(end - start) / steps`.
The interval may run backwards, when `end` is below `start`. An interval of zero
length returns `initial`. A `steps` below 1 stops the program.

When the slope depends only on `t`, one Runge-Kutta step is Simpson's rule on
that step, so a cubic slope is integrated exactly, while Euler's method gives a
left-endpoint sum. The tests check the results against closed forms such as
`exp(t)`, `exp(-t^2)` and `sin(t)`.

---

Solution: [`euler_and_runge_kutta.mi`](euler_and_runge_kutta.mi) · Tests: [`euler_and_runge_kutta_test.mi`](euler_and_runge_kutta_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
