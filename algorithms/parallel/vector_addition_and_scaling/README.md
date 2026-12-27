# Vector addition, scaling and dot product in Miri

Vector arithmetic works on two lists of numbers position by position. It is
the simplest data-parallel workload: every position is independent of every
other, so the work can be spread over as many workers as there are positions.
Write these operations in the Miri programming language, a statically typed,
natively compiled programming language with first-class GPU programming.

Write four functions over lists of numbers, where the numbers may be `int` or
`float`:

- `add(a, b)` returns the list whose element `i` is `a[i] + b[i]`.
- `scale(factor, a)` returns the list whose element `i` is `factor * a[i]`.
- `axpy(alpha, x, y)` returns the list whose element `i` is
  `alpha * x[i] + y[i]`. The name comes from the BLAS routine for
  "a times x plus y", the update at the heart of many numerical methods.
- `dot(a, b, zero)` returns the sum of `a[i] * b[i]` over every position. The
  caller passes `zero`, the additive identity of the element type (`0` for
  `int`, `0.0` for `float`), and it is the answer for two empty lists.

`add` and `axpy` return an error when the two lists differ in length, since
the extra elements would have no partner. `dot` does the same. The caller's
lists are never changed: each result is a new list. Empty lists give empty
lists, and `scale` of an empty list is empty.

Each position of `add`, `scale` and `axpy` is computed on its own, so all of
them can run at once. The dot product has two stages: the products at each
position are independent and can run at once, and then the products are added
up in order. Summing is a reduction, where every step depends on the last, and
that step stays a plain sequential loop.

---

Solution: [`vector_addition_and_scaling.mi`](vector_addition_and_scaling.mi) · Tests: [`vector_addition_and_scaling_test.mi`](vector_addition_and_scaling_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
