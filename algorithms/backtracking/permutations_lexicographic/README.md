# Permutations in lexicographic order in Miri

Write `permutations_lexicographic(items)`, which returns every distinct
arrangement of a list in lexicographic order. The list may hold equal items,
and each distinct arrangement must appear exactly once: the problem is also
called permutations with duplicates, or unique permutations.

- Return the permutations as a list of lists, sorted ascending: one
  permutation comes before another when, at the first place where they
  differ, its item is the smaller. For `[1, 2, 1]` the result is `[1, 1, 2]`,
  `[1, 2, 1]`, `[2, 1, 1]`.
- The order of the input does not matter. A list of n items with groups of
  equal items of sizes a, b, … has n! / (a! b! …) permutations; a list whose
  items are all equal has one.
- The empty list has one permutation, the empty list.
- Work for any element type that can be ordered and compared, and leave the
  caller's list unchanged.
- Build the permutations by backtracking, never producing a repeated one and
  then discarding it: at most O(n^2) work per permutation returned.

---

Solution: [`permutations_lexicographic.mi`](permutations_lexicographic.mi) · Tests: [`permutations_lexicographic_test.mi`](permutations_lexicographic_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
