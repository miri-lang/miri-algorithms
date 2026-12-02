# Edit distance in Miri

Write `edit_distance(source, target)`, which returns the Levenshtein distance
between two strings: the smallest number of single-character insertions,
deletions and substitutions that turn `source` into `target`.

- A character is one Unicode character, not one byte: `"naïve"` and `"naive"`
  are one substitution apart.
- Comparison is exact, so letter case matters.
- Use dynamic programming in O(n * m) time, and keep only as much of the
  table as the recurrence needs: O(m) space, not O(n * m).

---

Solution: [`edit_distance.mi`](edit_distance.mi) · Tests: [`edit_distance_test.mi`](edit_distance_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
