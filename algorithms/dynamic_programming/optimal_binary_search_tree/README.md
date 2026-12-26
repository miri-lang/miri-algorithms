# Optimal binary search tree in Miri

Write `optimal_binary_search_tree(hits, misses)`, which builds the binary
search tree over a sorted list of keys that makes searches cheapest on
average, when each key and each gap between keys is searched for with a known
frequency. The problem is also called Knuth's optimal binary search tree.

- The keys are sorted and numbered from 0. `hits[i]` is how often key i is
  searched for.
- A search for a value that is not a key ends in one of the gaps. `misses[i]`
  is how often a search ends in the gap before key i, so `misses` has one more
  entry than `hits`: the last one is the gap after the final key.
- A key or gap at depth d costs d comparisons, the root being at depth 1. The
  cost of a tree is the sum, over every key and gap, of its frequency times its
  depth.
- Return a `SearchTree` holding the least cost, `cost`, and the tree itself,
  as a table of roots: `roots[a][b]` is the root of the best tree over keys a
  to b - 1.
- Provide `preorder_keys(roots, first, last)`, which lists the keys of the tree
  over keys `first` to `last - 1` in preorder: each root before its left and
  right parts.
- Every frequency must be zero or more, and `misses` must have one more entry
  than `hits`; anything else stops the program.
- With no keys the tree is the single gap, costing `misses[0]`.
- Of several trees of equal cost, choose the one whose root is the earliest
  key, and the same inside each subtree.
- Every cost must fit in an `int`; dividing `cost` by the total frequency gives
  the expected cost of a search.
- Use dynamic programming over ranges of keys, in O(n^3) time and O(n^2) space.
- The lists passed in are left as they were.

---

Solution: [`optimal_binary_search_tree.mi`](optimal_binary_search_tree.mi) · Tests: [`optimal_binary_search_tree_test.mi`](optimal_binary_search_tree_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
