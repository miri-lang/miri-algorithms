# Square root by Newton's method in Miri

The square root of a number `v` is the number `r` with `r * r = v`. Newton's
method, also called Heron's method, finds it by repeating one step: replace the
estimate `x` by the average of `x` and `v / x`. Two functions are needed here:
one for a real number, to a stated tolerance, and one for an integer, which
returns the floor of its square root exactly.

Write `square_root(value, tolerance)`. `value` is a `float` and `tolerance` a
`float`. It returns `Result<float, String>`:

- The square root of `value` within a relative `tolerance`: the result differs
  from the true root by about `tolerance` times its own size. A tolerance of
  zero runs until rounding stops the estimate falling.
- `Result.Err` for a negative `value` or a negative `tolerance`.
- `0.0` for `0.0`, and a root above `value` below one, as for `0.25`.

Write `integer_square_root(value)`. `value` is an `int`, and the function
returns `Result<int, String>`:

- The largest integer whose square is at most `value`, the floor of the square
  root. It is exact for every `int`, including the largest one.
- `Result.Err` for a negative `value`, which has no real square root.

Both functions return a value and leave nothing else changed.

The cost is the number of steps. The real root takes a few dozen steps at most
for any `float`. The integer root starts from 2^32, above the root of every
`int`, and takes at most about 35 steps.

---

Solution: [`newton_square_root.mi`](newton_square_root.mi) · Tests: [`newton_square_root_test.mi`](newton_square_root_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
