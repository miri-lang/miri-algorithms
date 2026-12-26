# Expression parser in Miri

A parser reads source text and builds the structure it describes. This one is
a recursive descent parser, the usual hand-written kind, for whole-number
arithmetic, and it builds an expression tree. It is written in the Miri
programming language, a statically typed, natively compiled programming
language with first-class GPU programming.

Write the parser, the tree, the evaluation and the printing as follows.

- The source is a sum of products of unary expressions and powers, with
  parentheses, written with the binary operators `+`, `-`, `*`, `/` and `^`,
  and the prefix minus. A product binds tighter than a sum, so `1 + 2 * 3` is
  `1 + (2 * 3)`. A power binds tighter than a product. A minus in front binds
  looser than a power, so `-2 ^ 2` is `-(2 ^ 2)`, which is -4, and `(-2) ^ 2`
  is 4. Subtraction and division group from the left, so `10 - 4 - 3` is 3.
  A power groups from the right, so `2 ^ 3 ^ 2` is `2 ^ (3 ^ 2)`, which is 512.
  A minus may follow an operator, as in `2 * -3`, and the exponent of a power
  may carry a minus, as in `2 ^ -1`.
- `parse_expression(source)` returns the tree for the text. Spaces between
  tokens are ignored. Numbers are whole numbers, with no decimal point. The
  result is an error that names the position, counting characters from 0, of
  the first character that does not fit: a missing operand or a missing `)`,
  two numbers side by side, a stray `)`, an unknown character, or a number too
  large for an int. An empty source is an error at position 0.
- `evaluate(expression)` returns the value of the tree as a result. Division
  uses truncation toward zero, so `-7 / 2` is -3. A division by zero, and a
  power with a negative exponent, are errors.
- `to_text(expression)` writes the tree as text with spaces around binary
  operators, and parentheses only where the grouping needs them, so
  `(1 + 2) * 3` keeps its parentheses and `1 * 2 + 3` has none. Parsing the text
  gives back a tree with the same value and the same text.

The text passed in is not changed. Parsing, printing and evaluating each take
time proportional to the size of the tree, and the recursion goes as deep as
the nesting of the expression.

---

Solution: [`expression_parser.mi`](expression_parser.mi) · Tests: [`expression_parser_test.mi`](expression_parser_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
