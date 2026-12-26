# Shunting-yard algorithm in Miri

The shunting-yard algorithm, due to Edsger Dijkstra, turns an infix expression,
the way people write arithmetic, into postfix order, also called reverse Polish
notation, in which each operator comes after its operands. A postfix expression
needs no parentheses and can be evaluated with a stack. This version is written
in the Miri programming language, a statically typed, natively compiled
programming language with first-class GPU programming.

The input is a list of tokens, each a number (`Number`, holding an int), one of
the binary operators `Plus` for `+`, `Minus` for `-`, `Star` for `*`, `Slash`
for `/` and `Caret` for `^`, or a parenthesis, `LeftParen` or `RightParen`.

- `to_postfix(tokens)` returns the same numbers and operators in postfix order,
  with the parentheses removed. The precedence is the usual one: `*` and `/`
  bind tighter than `+` and `-`, and `^` binds tighter than all of them. The
  operators `+`, `-`, `*` and `/` group from the left, so `8 - 3 - 2` is
  `(8 - 3) - 2`, and `^` groups from the right, so `2 ^ 3 ^ 2` is
  `2 ^ (3 ^ 2)`.
- A minus must have an operand before it. Unary minus, as in `-3` or `2 * -3`,
  is not supported and is an error.
- The result is a success holding the postfix tokens, or an error that names
  the index of the token, counting from 0, where the expression goes wrong.
  Errors cover an unmatched left or right parenthesis, two operands with no
  operator between them, an operator where an operand is expected, an
  expression that ends before an operand, and an empty expression.
- `tokens_text(tokens)` writes tokens as text, one space between them, so a
  postfix result can be read as `1 2 + 3 *`.

The tokens passed in are not changed. The work takes time proportional to the
number of tokens, since each token is pushed and popped at most once.

---

Solution: [`shunting_yard.mi`](shunting_yard.mi) · Tests: [`shunting_yard_test.mi`](shunting_yard_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
