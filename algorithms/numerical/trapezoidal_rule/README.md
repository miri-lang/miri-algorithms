# Trapezoidal rule in Miri

The trapezoidal rule estimates the definite integral of a function `f` from
`low` to `high`: the area between the graph and the horizontal axis. The
interval is cut into equal pieces, and on each piece the curve is replaced by
the straight chord joining its two ends. The areas of the resulting trapezia
add up to the estimate. It is also called the trapezoid rule, and it is the
composite form of the rule for one trapezium.

Write `trapezoidal_rule(f, low, high, intervals)`. `f` is a function from
`float` to `float`. `low` and `high` are `float`s, and `intervals` is an `int`.
It returns a `float`:

- The estimate of the integral with `intervals` equal pieces. The two ends
  count half each, and the points inside count fully.
- The result is signed: swapping `low` and `high` negates it, and equal ends
  give zero.
- Exact for any straight line, whatever the number of pieces.
- For a smooth `f` the error is about `(high - low)^3 / (12 * intervals^2)`
  times the average of the second derivative of `f`. Doubling `intervals`
  therefore cuts the error about fourfold.
- Panics when `intervals` is below one, since there is then no piece to measure.

The cost is `intervals + 1` evaluations of `f`. Neither `f` nor the ends are
changed.

---

Solution: [`trapezoidal_rule.mi`](trapezoidal_rule.mi) · Tests: [`trapezoidal_rule_test.mi`](trapezoidal_rule_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
