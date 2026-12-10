# Binary strings without adjacent ones in Miri

Write `binary_strings_without_adjacent_ones(length)`, which returns every
string of the given length made of the characters `"0"` and `"1"` in which no
two `"1"`s stand next to each other. These are also called Fibonacci strings,
because there are F(n + 2) of them for length n.

- Return the strings in lexicographic order: for length 3, `"000"`, `"001"`,
  `"010"`, `"100"`, `"101"`.
- Length zero has exactly one such string, the empty one. A negative length
  has none.
- Build the strings by backtracking, one character at a time, never making a
  choice that breaks the rule, so that the work is proportional to the
  output: O(n) per string, and recursion no deeper than n.

---

Solution: [`binary_strings_without_adjacent_ones.mi`](binary_strings_without_adjacent_ones.mi) · Tests: [`binary_strings_without_adjacent_ones_test.mi`](binary_strings_without_adjacent_ones_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
