# Monte Carlo estimate of pi on the GPU in Miri

A Monte Carlo estimate, also called a random-sampling estimate, finds an
unknown quantity by drawing random points and counting how many fall where the
answer says they should. For pi, draw points uniformly in the unit square and
count those inside the quarter circle of radius 1. That region has area pi / 4,
so four times the fraction of hits approaches pi. The points are independent of
one another, so the draws are spread over many GPU threads, each with its own
stream of numbers. Write it in the Miri programming language, a statically
typed, natively compiled programming language with first-class GPU programming.

The task is two functions, both taking a seed and a number of threads with the
samples each thread draws:

- `quarter_circle_hits(seed, threads, samples_per_thread)` returns how many of
  the `threads * samples_per_thread` points fall inside the quarter circle, a
  whole number from 0 to the number of points.
- `estimate_pi(seed, threads, samples_per_thread)` returns four times the hits
  divided by the number of points, as a float.

The work runs on the GPU. Each thread draws its points from a counter-based
generator: the generator is a function of the seed, the thread index and the
number of the draw within that thread, with no state carried from one draw to
the next. The thread index and the seed must both affect the stream, so that
two threads do not repeat each other and two seeds give different points. The
generator is written in the solution file; nothing is read from the environment
or a clock. The same seed always gives the same count, whatever order the
threads run in.

Each thread counts its own hits, and the hits are added into one counter that
the host reads back once. Points are drawn on a grid of whole steps, so the
test for a point inside the circle can be done exactly in 32-bit integers and
does not depend on rounding. Both functions stop the program when there are
fewer than one thread or fewer than one sample per thread.

The cost is O(threads * samples_per_thread) draws, spread over the threads, and
O(1) memory on the device beyond the counter.

---

Solution: [`device_monte_carlo.mi`](device_monte_carlo.mi) · Tests: [`device_monte_carlo_test.mi`](device_monte_carlo_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
