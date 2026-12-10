# Generate parentheses in Miri

Write `generate_parentheses(pairs)`, which returns every balanced string of
`pairs` pairs of parentheses: every well-formed way to open and close them.

- A string is balanced when each of its prefixes holds at least as many `(`
  as `)`, and the whole string holds as many of each.
- Return the strings in lexicographic order, `(` before `)`. Three pairs give
  `((()))`, `(()())`, `(())()`, `()(())`, `()()()`.
- There are C(n) strings for n pairs, C(n) being the n-th Catalan number.
- Zero pairs give one string, the empty one; a negative count gives none.
- Build the strings by backtracking, adding a parenthesis only where the
  string can still be completed, so no unbalanced string is ever built:
  O(n) work per string returned.

---

Solution: [`generate_parentheses.mi`](generate_parentheses.mi) · Tests: [`generate_parentheses_test.mi`](generate_parentheses_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
