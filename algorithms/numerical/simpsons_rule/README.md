# Simpson's rule in Miri

Simpson's rule estimates the definite integral of a function `f` from `low` to
`high`, the area between its graph and the horizontal axis. The interval is cut
into an even number of equal pieces, and each pair of neighbouring pieces is
replaced by the parabola through its three points. The areas under the
parabolas add up to the estimate, with the interior points weighted 4 and 2 in
turn. It is also called Simpson's 1/3 rule, and it is the composite form of
Simpson's rule for a single parabola.

Write `simpsons_rule(f, low, high, intervals)`. `f` is a function from `float`
to `float`. `low` and `high` are `float`s, and `intervals` is an `int`. It
returns a `float`:

- The estimate of the integral with `intervals` equal pieces. The interior
  points are weighted 4, 2, 4, 2 and so on, the ends 1.
- The result is signed: swapping `low` and `high` negates it, and equal ends
  give zero.
- Exact for any cubic, and therefore for any polynomial of degree three or less.
- For a smooth `f` the error is about `(high - low)^5 / (180 * intervals^4)`
  times the average of the fourth derivative of `f`. Doubling `intervals`
  therefore cuts the error about sixteenfold.
- Panics when `intervals` is below two or odd. The pieces must pair up into
  parabolas, so an odd count has no rule to give.

The cost is `intervals + 1` evaluations of `f`. Neither `f` nor the ends are
changed.

---

Solution: [`simpsons_rule.mi`](simpsons_rule.mi) · Tests: [`simpsons_rule_test.mi`](simpsons_rule_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
