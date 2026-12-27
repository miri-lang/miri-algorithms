# Odd-even transposition sort in Miri

Odd-even transposition sort, also called brick sort, is a sorting method built
from neighbour comparisons only: in alternate phases, every pair of adjacent
elements starting at an even position is compared, then every pair starting at
an odd position. Each pair leaves its smaller element on the left. It is a
parallel relative of bubble sort, and it suits a machine that can compare all
the pairs of one phase at once. Write it in the Miri programming language, a
statically typed, natively compiled programming language with first-class GPU
programming.

The task is a function `odd_even_transposition_sort(items)` that takes a list
and returns a new list holding the same elements in ascending order. It is
generic: the elements may be any type whose values can be compared with `<` and
`>`, so integers and strings both work. The list passed in is never changed.
An empty list gives an empty list, and a single element is returned unchanged.
Duplicates are kept, and lists of any length are accepted, odd lengths
included.

The sort runs in phases, and a list of `n` elements takes `n` phases, which is
enough for any input. In an even phase the pairs are (0, 1), (2, 3), and so on.
In an odd phase they are (1, 2), (3, 4), and so on. Each pair is put in order,
the smaller element to the left, and an element at the end of the list with no
partner in a phase keeps its place for that phase.

The cost is O(n²) comparisons in total, since there are `n` phases of about `n/2`
pairs each.

What is parallel about this formulation: within one phase the pairs are
disjoint, so no pair's result depends on another pair's in that phase. The new
value of each element is decided by its own phase partner, read from the list
before the phase. A solution therefore computes every element's new value for a
phase in one pass that reads the previous list and writes a fresh one, and the
phases run one after another. With one processor per element, the whole sort
takes `n` rounds.

---

Solution: [`odd_even_transposition_sort.mi`](odd_even_transposition_sort.mi) · Tests: [`odd_even_transposition_sort_test.mi`](odd_even_transposition_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
