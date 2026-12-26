# Lagrange interpolation in Miri

Lagrange interpolation finds the polynomial that passes through a given set of
points. It is also called Lagrange polynomial interpolation. Given `n` points
with distinct `x` values, the polynomial of degree below `n` through them is
unique, and the method builds it as a sum of one basis polynomial per point.

Points are given as two lists of floats, `xs` and `ys`, with `ys[i]` the value
at `xs[i]`. Write two functions:

- `interpolate_at(xs, ys, x)` returns the value at `x` of the interpolating
  polynomial, as a `Result<float, String>`.
- `interpolation_coefficients(xs, ys)` returns the coefficients of that
  polynomial, constant term first, as a `Result<[float], String>`. Coefficient
  `k` multiplies `x^k`.

Both return an `Err` when the points cannot be interpolated: when there are no
points, when `xs` and `ys` have different lengths, or when two `x` values are
equal. A repeated `x` would divide by zero in the basis, so it is refused rather
than given a value.

If the points come from a polynomial of degree below `n`, the interpolant is that
polynomial. For example, four samples of a cubic recover its four coefficients.
Results are correct up to floating-point rounding: the value at a point agrees
with the true polynomial to about `1e-9` for a few points of moderate spread, and
the rounding error grows with the number of points. The coefficient form suits
a modest number of points; the value form is the one to use for many points
with a single evaluation.

The arguments are not changed. The value costs O(n^2) and the coefficients
O(n^3) for `n` points, with O(n) space for the coefficients.

---

Solution: [`lagrange_interpolation.mi`](lagrange_interpolation.mi) · Tests: [`lagrange_interpolation_test.mi`](lagrange_interpolation_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
