# Edit distance

Write `edit_distance(source, target)`, which returns the Levenshtein distance
between two strings: the smallest number of single-character insertions,
deletions and substitutions that turn `source` into `target`.

- A character is one Unicode character, not one byte: `"naïve"` and `"naive"`
  are one substitution apart.
- Comparison is exact, so letter case matters.
- Use dynamic programming in O(n * m) time, and keep only as much of the
  table as the recurrence needs: O(m) space, not O(n * m).
