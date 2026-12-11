# Regular expression matching in Miri

Regular expression matching checks whether a whole text matches a pattern. This
is the small form with two operators. Write `matches_regex(text, pattern)`,
which returns whether the whole of `text` matches `pattern`, or an error when
the pattern is malformed.

- `.` matches any one character.
- `*` makes the character or `.` before it match zero or more times, so `a*`
  matches "", "a" and "aaa", and `.*` matches any text.
- The whole text must match the whole pattern: "aa" does not match `a`, but
  it matches `a*` and `.*`.
- An empty pattern matches only the empty text.
- A `*` must follow a character or `.`. A pattern that starts with `*`, or that
  has `**` (a `*` after another `*`), is refused with an error that names the
  position in characters of the `*` at fault.
- Characters are whole: an accented letter, a CJK character or an emoji is one
  character, so `.` matches it as one.

Examples: `mis*is*p*.` does not match "mississippi", while `a*a*a*a*b` matches
a run of a's followed by a "b" without any backtracking blow-up.

The cost must be O(n · m) for a text of n characters and a pattern of m
elements, and linear in m for the extra space. The inputs are left as they
were.

---

Solution: [`regular_expression_matching.mi`](regular_expression_matching.mi) · Tests: [`regular_expression_matching_test.mi`](regular_expression_matching_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
