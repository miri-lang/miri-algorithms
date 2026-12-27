# GPU reduction in Miri

A reduction combines all the elements of an array into one value with an
operation such as addition, minimum or maximum. Done one element after another
it takes n - 1 steps in sequence. On a graphics processor it is done as a tree:
each round combines neighbouring pairs, all at once, so the array shrinks by
half each time and one value is left after about log₂ n rounds. This is the
standard parallel reduction, a tree fold or sum reduction. Write it in the
Miri programming language, a statically typed, natively compiled programming
language with first-class GPU programming.

The task is four functions on fixed-size arrays, which run on the device. The
array's length `Size` is a value parameter:

- `device_sum(values)` returns the sum of an array of 32-bit integers. The sum
  of no elements is 0.
- `device_minimum(values)` returns the smallest element of an array of 32-bit
  integers as an optional value, `None` for an array of no elements.
- `device_maximum(values)` returns the largest element likewise, `None` for an
  array of no elements.
- `device_float_sum(values)` returns the sum of an array of 32-bit floats. The
  sum of no elements is 0.0. Because the tree adds nearby pairs first, its
  rounding differs from a running total, and the result is correct to within
  rounding, not bit for bit.

Lengths need not be powers of two, and negative values are reduced with their
signs. Integer overflow stops the program, as it does on the host. The array
passed in is never changed.

Each round is one launch. A launch with `count` live values writes
`ceil(count / 2)` results into a second buffer: slot `i` holds the combination
of values `2i` and `2i + 1`, or only value `2i` when there is no partner. The
buffers then swap roles and the count halves. Within a launch every pair is
independent, so the whole round runs at once, and no thread reads a value that
another thread writes in the same launch.

The cost is O(n) combining operations in total and ceil(log₂ n) launches, with
O(n) memory on the device for the second buffer.

---

Solution: [`device_reduction.mi`](device_reduction.mi) · Tests: [`device_reduction_test.mi`](device_reduction_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
