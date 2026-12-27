# GPU histogram in Miri

A histogram counts how many values fall into each of a fixed set of bins. It is
the classic case of many threads updating the same counters at once: when
several threads meet the same bin, their increments must not be lost. The
standard answer on a graphics processor is an atomic add per increment, which
makes each update indivisible without any ordering between threads. Write it in
the Miri programming language, a statically typed, natively compiled
programming language with first-class GPU programming.

The task is one function on fixed-size arrays of 32-bit integers, which runs on
the device:

- `device_histogram(values)` takes an array of `Size` integers and a number of
  bins `Bins`, both value parameters, and returns a list of `Bins` counts.
  Element `b` of the result is how many elements of `values` equal `b`.

A value outside 0 through `Bins - 1` is not counted in any bin, and a negative
value is not an error. An array of no elements gives all zeros. The array
passed in is never changed.

Every element is one thread's work: it reads its value and adds one to the
counter of its bin. Counters are updated with atomic additions, so threads that
share a bin do not lose each other's increments, and the order in which they
run does not change the result.

The cost is O(n) increments, one per element, and O(bins) memory on the device
for the counters. Bins with many hits take longer than bins with few, because
their adds are serialised, but the total work is the same.

---

Solution: [`device_histogram.mi`](device_histogram.mi) · Tests: [`device_histogram_test.mi`](device_histogram_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
