# Bitonic sorting network in Miri

A bitonic sorting network, also called Batcher's bitonic sort, is a sorting
method whose sequence of comparisons is fixed in advance by the length of the
list. Its comparisons never depend on the values, so the same schedule sorts
every list of the same length, and every comparison within one step is
independent of the others. That is what makes it suit parallel hardware. Write
it in the Miri programming language, a statically typed, natively compiled
programming language with first-class GPU programming.

The task is a function `bitonic_sorting_network(items)` that takes a list and
returns a new list holding the same elements in ascending order. It is generic:
the elements may be any type whose values can be compared with `<` and `>`, so
integers and strings both work. The list passed in is never changed. An empty
list gives an empty list and a single element is returned unchanged.

The length must be a power of two, one, two, four, eight and so on. Any other
length, such as 3 or 12, returns `Result.Err` with a message that names the
length. Duplicates are kept.

The schedule has stages `k` = 2, 4, 8, and so on up to the length. Each stage
has steps `j` = k/2, k/4, down to 1. In a step, every position `i` is paired
with the position `i XOR j`, the position whose index differs from `i` in the
single bit `j`. Within a pair, the lower index takes the smaller value and the
upper index the larger, when the block of `k` positions containing `i` sorts
upward; in a block that sorts downward the roles are reversed. A block sorts
upward when bit `k` of its index is 0 and downward when it is 1. This schedule
turns every pair of neighbouring blocks into a bitonic sequence, and the later
steps sort each one.

The cost is O(n log² n) comparisons, and the schedule has about log² n / 2
steps one after another, for `n` elements. The space beyond the returned list
is O(n).

What is parallel about this formulation: within one step, the pairs are
disjoint, so each position's new value depends only on its own value and its
partner's, both read from the list before the step. Every position can be
computed at the same time, one pass per step, and the steps run in sequence.
A solution therefore reads the previous list and writes a fresh one for each
step, and the two swap after the step.

---

Solution: [`bitonic_sorting_network.mi`](bitonic_sorting_network.mi) · Tests: [`bitonic_sorting_network_test.mi`](bitonic_sorting_network_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
