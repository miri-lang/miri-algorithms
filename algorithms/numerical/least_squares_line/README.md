# Least-squares line in Miri

A least-squares line is the straight line `y = a + b x` that fits a set of
points best, in the sense that the sum of the squared vertical distances from
the points to the line is as small as it can be. It is the line of linear
regression, also called the line of best fit, and it is the usual first model
of how one quantity changes with another. Its slope `b` is the rate of change,
and its intercept `a` is the value at `x = 0`.

Write `least_squares_line(points)` for the Miri programming language, a
statically typed, natively compiled programming language with first-class GPU
programming. `points` is a list of `Point` values, each with a float `x` and a
float `y`. The function returns `Result.Ok` holding a `Line`, with three float
fields: `intercept`, the value `a`; `slope`, the value `b`; and `r_squared`, the
coefficient of determination. `r_squared` is the share of the spread of `y`
that the line accounts for. It is one when the points lie on a line, and near
zero when `x` tells nothing about `y`.

Two points give the line through them. Points that lie exactly on a line give
that line, with `r_squared` of one, up to rounding. When every `y` is the same,
the line is flat with slope zero and `r_squared` of one. Compute the sums about
the means of `x` and `y`, not with the raw sums of squares, so that large
values of `x` do not cost digits.

A list of fewer than two points, and a list in which every `x` is the same,
give `Result.Err`, since no single line `y = a + b x` is determined by them.
The list of points is not changed.

The fit takes O(n) time for `n` points and O(1) space beyond them.

---

Solution: [`least_squares_line.mi`](least_squares_line.mi) · Tests: [`least_squares_line_test.mi`](least_squares_line_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
