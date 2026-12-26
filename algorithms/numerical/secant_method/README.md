# Secant method in Miri

The secant method finds a root of a function `f`: a number `x` with `f(x) = 0`,
without needing the derivative of `f`. It starts from two estimates. The line
through the two points `(x, f(x))` is followed to where it meets zero, and that
meeting point replaces the older estimate. Each step needs only one new
evaluation of `f`. It is the same idea as Newton's method with the tangent
replaced by a secant, and it is also called the secant root method.

Write `secant_method(f, first, second, tolerance, max_iterations)`. `f` is a
function from `float` to `float`; `first`, `second` and `tolerance` are
`float`s and `max_iterations` is an `int`. It returns `Result<Root, String>`,
where a `Root` has the fields `value` (a `float`) and `iterations` (an `int`):

- The steps run from the starts `first` and `second`. The first step whose size
  is at most `tolerance` ends the search, and its new estimate is `value`, the
  root to within `tolerance`. `iterations` counts the steps taken, that final
  one included.
- `Result.Err` when `tolerance` is not positive, when `max_iterations` is below
  one, when `f` takes the same value at the two latest estimates (the secant is
  flat and has no zero, as with equal starts), or when no step is within
  `tolerance` after `max_iterations` steps.

Near a simple root the error falls by about the golden ratio, 1.618, at each
step. That is slower than Newton's method, which squares the error, so the
secant method usually takes a few more steps, but it never evaluates a
derivative. Each step evaluates `f` once, and `first` and `second` are not
changed.

---

Solution: [`secant_method.mi`](secant_method.mi) · Tests: [`secant_method_test.mi`](secant_method_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
