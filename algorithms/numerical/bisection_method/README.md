# Bisection method in Miri

The bisection method finds a root of a continuous function `f`: a number `x`
with `f(x) = 0`. It needs an interval `[low, high]` whose ends have opposite
signs, so the function changes sign somewhere inside it. The midpoint of the
interval is evaluated, and the half that still has a sign change at its ends
is kept. Each step halves the interval and keeps the root inside it. It is also
called the interval halving method, or binary chopping.

Write `bisection_method(f, low, high, tolerance)`. `f` is a function from
`float` to `float`, and `low`, `high` and `tolerance` are `float`s. It returns
`Result<Root, String>`, where a `Root` has the fields `value` (a `float`) and
`iterations` (an `int`):

- `value` is a root of `f` within `tolerance` of the true root, the midpoint of
  the final interval. The interval is halved until its half-width is at most
  `tolerance`.
- `iterations` is the number of midpoints evaluated, at most
  log2((high - low) / tolerance).
- A root at either end is returned exactly, with zero iterations.
- `Result.Err` when `low` is not below `high`, when `tolerance` is not
  positive, or when `f` has the same sign at both ends, which leaves no sign
  change to bracket a root.

The function `f` must be continuous on the interval. Where it is not, the
result is still a point where the sign changes, but it need not be a root.
Neither `f` nor the interval is changed.

The cost is one evaluation of `f` per step, so about log2((high - low) /
tolerance) evaluations in all.

---

Solution: [`bisection_method.mi`](bisection_method.mi) · Tests: [`bisection_method_test.mi`](bisection_method_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
