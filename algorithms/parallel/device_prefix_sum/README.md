# GPU prefix sum (Hillis–Steele) in Miri

A prefix sum, also called a running total, cumulative sum or inclusive scan,
gives for each position the sum of the elements up to it. The Hillis–Steele
method computes all of them in a fixed number of rounds of doubling reach, and
on a graphics processor each round is one launch in which every position is
updated at once. It was published by W. Daniel Hillis and Guy L. Steele Jr.
Write it in the Miri programming language, a statically typed, natively
compiled programming language with first-class GPU programming.

The task is one function on fixed-size arrays of 32-bit integers, which runs on
the device:

- `device_prefix_sum(values)` takes an array of `Size` elements, where `Size` is
  a value parameter, and returns an array of the same size in which element `i`
  is the sum of elements 0 through `i`.

An array of no elements gives an empty array, and a single element is its own
sum. Lengths need not be powers of two, and negative numbers are summed with
their signs. The array passed in is never changed. As on the host, integer
overflow stops the program.

Each round has an offset, which starts at 1 and doubles after every round until
it reaches the length of the array. In a round, each element adds the element
`offset` places before it, or keeps its value when there is none. The round
reads the values the previous round wrote and writes a second buffer, then the
two buffers swap roles. After `ceil(log2 n)` rounds every element holds its
full prefix sum.

The cost is O(n log n) additions in total, ceil(log₂ n) launches of n threads
each, and O(n) memory on the device for the second buffer. The depth is
logarithmic where a running total takes n steps in sequence.

Why the rounds are race-free: within a launch, every thread reads only the
buffer the previous launch wrote and writes its own element of the other
buffer. No thread reads an element another thread writes in the same launch,
which is what lets the whole round run at once.

---

Solution: [`device_prefix_sum.mi`](device_prefix_sum.mi) · Tests: [`device_prefix_sum_test.mi`](device_prefix_sum_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
