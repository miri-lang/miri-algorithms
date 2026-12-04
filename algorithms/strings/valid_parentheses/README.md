# Valid parentheses in Miri

Write `is_balanced(text)`, which says whether the brackets in a text are
balanced, also called the balanced brackets or matching parentheses problem.

The brackets are the three pairs `()`, `[]` and `{}`. A text is balanced when
every opening bracket is closed by a closing bracket of the same kind, and
brackets close in the reverse order of their opening: `{[()]}` is balanced,
`([)]` is not. A closing bracket with nothing open before it, or an opening
bracket never closed, makes the text unbalanced.

Every other character is ignored: letters, digits, spaces and the brackets of
other scripts, such as `«»` or the fullwidth `（）`. The text may hold any
characters, and is read character by character. An empty text, or one without
brackets, is balanced.

The function runs in time linear in the length of the text.

---

Solution: [`valid_parentheses.mi`](valid_parentheses.mi) · Tests: [`valid_parentheses_test.mi`](valid_parentheses_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
