# Newton-Raphson method in Miri

The Newton-Raphson method finds a root of a differentiable function `f`: a
number `x` with `f(x) = 0`. From an estimate `x`, it follows the tangent line
of `f` at `x` to where that line meets zero, and takes the meeting point as the
next estimate. It is also called Newton's method. Near a simple root, the
number of correct digits roughly doubles at each step.

Write `newton_raphson(f, derivative, start, tolerance, max_iterations)`. `f` and
`derivative` are functions from `float` to `float`, where `derivative` is the
derivative of `f`. `start` and `tolerance` are `float`s and `max_iterations` is
an `int`. It returns `Result<Root, String>`, where a `Root` has the fields
`value` (a `float`) and `iterations` (an `int`):

- The steps run from `start`. The first step whose size is at most `tolerance`
  ends the search, and its new estimate is `value`, the root to within
  `tolerance`. `iterations` counts the steps taken, that final one included.
- `Result.Err` when `tolerance` is not positive, when `max_iterations` is below
  one, when the derivative is zero at an estimate, where the tangent is flat,
  or when no step is within `tolerance` after `max_iterations` steps. A cycle
  that never converges is an example of the last case.

Each step evaluates `f` and `derivative` once. `start` is not changed.

---

Solution: [`newton_raphson.mi`](newton_raphson.mi) · Tests: [`newton_raphson_test.mi`](newton_raphson_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
