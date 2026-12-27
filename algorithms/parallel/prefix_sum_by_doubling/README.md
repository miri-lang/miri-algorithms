# Parallel prefix sum (Hillis–Steele) in Miri

A prefix sum, also called a running total, cumulative sum or inclusive scan,
gives for each position the sum of the elements up to it. The Hillis–Steele
method computes all of them in a fixed number of rounds of doubling reach, so
that every round is a single step in which all the positions are updated at
once. It was published by W. Daniel Hillis and Guy L. Steele Jr. Write it in
the Miri programming language, a statically typed, natively compiled
programming language with first-class GPU programming.

The task is two functions on lists of integers:

- `inclusive_prefix_sums(items)` returns a list of the same length in which
  element `i` is the sum of elements 0 through `i`.
- `exclusive_prefix_sums(items)` returns a list of the same length in which
  element `i` is the sum of elements 0 through `i - 1`, so element 0 is 0.

An empty list gives an empty list for both, and a single element is its own
inclusive sum and has exclusive sum 0. Lengths need not be powers of two, and
negative numbers are summed with their signs. The list passed in is never
changed. Integer overflow stops the program.

The inclusive sums are computed in rounds. In the first round, each element
adds the element one place before it, when there is one. In the next round the
offset is 2, then 4, and so on, doubling each time, until the offset reaches the
length of the list. Each element adds the element `offset` places before it, or
keeps its value when there is none. After `ceil(log2 n)` rounds, every element
holds its full prefix sum. The exclusive sums are then the inclusive sums
shifted one place to the right, with 0 at the front.

The cost is O(n log n) additions in total and O(n) space beyond the returned
lists. The number of rounds is ceil(log₂ n), so the method takes logarithmic
depth where a running total takes n steps.

What is parallel about this formulation: within one round, every element's new
value is its own value plus one earlier value, and both are read from the list
before the round. No element's new value depends on another's new value in the
same round, so all the elements of a round can be added at once. The rounds
themselves run one after another, since each reads what the round before wrote.
A solution therefore reads the previous round's list and writes a fresh one,
then swaps the two buffers. The exclusive sums are one more pass over the
inclusive ones.

---

Solution: [`prefix_sum_by_doubling.mi`](prefix_sum_by_doubling.mi) · Tests: [`prefix_sum_by_doubling_test.mi`](prefix_sum_by_doubling_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
