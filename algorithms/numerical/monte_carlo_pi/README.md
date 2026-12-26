# Monte Carlo estimation of pi in Miri

A Monte Carlo method estimates a quantity from random samples. This one, a
dart-throwing estimate of pi, scatters random points over the unit square and
counts how many fall inside the quarter circle of radius 1 at the corner. The
quarter circle covers `pi / 4` of the square, so four times the share of points
inside estimates pi. It is also called the hit-or-miss method for pi.

Write `estimate_pi(samples, random)`, which returns the estimate as a `float`:

- `samples` is the number of points, and must be at least 1. Otherwise the
  program stops.
- `random` is a closure `fn(int) float`. It takes the number of a draw, counting
  from 0, and returns a float in `[0, 1)` for that draw. Sample `i` takes draws
  `2i` and `2i + 1` as its `x` and `y` coordinates. A point is inside when
  `x^2 + y^2` is at most 1.

The source is passed in, so the caller decides where the numbers come from. The
closure depends only on the draw number and keeps no state, so the same source
always gives the same estimate. Nothing is read from the environment.

The file also includes a source, `seeded_unit(seed, draw)`, which returns a
float in `[0, 1)` for a seed and a draw. It is the splitmix64 mixing function
applied to the seed moved on by the draw's position. Use it as the source with
`estimate_pi(100000, fn(draw int): seeded_unit(2024, draw))`.

The estimate's standard error after `n` samples is about `1.64 / sqrt(n)`. The
method is slow to converge: each extra digit of accuracy costs a hundred times
as many samples. Time is linear in the number of samples, with constant space.

---

Solution: [`monte_carlo_pi.mi`](monte_carlo_pi.mi) · Tests: [`monte_carlo_pi_test.mi`](monte_carlo_pi_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
