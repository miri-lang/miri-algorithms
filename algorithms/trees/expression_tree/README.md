# Expression tree in Miri

Write an expression tree for arithmetic in one variable, x: an expression is
held as a tree whose leaves are integer constants and x, and whose inner nodes
are operators with their operands. This is also called an abstract syntax
tree for arithmetic, and the tree is what symbolic differentiation works on.
The operators are sum, difference, product and negation.

- `evaluate(expression, x)` returns the value of the expression at x.
- `simplify(expression)` returns an equal expression with the obvious
  reductions done. Adding 0 to an expression, or an expression to 0, leaves
  the expression. Multiplying by 1 leaves the expression, and multiplying by 0
  gives 0. Two constants are combined into one: a sum, difference or product
  of constants is a constant. The value is the same for every x.
- `differentiate(expression)` returns the derivative of the expression with
  respect to x, by the sum, difference and product rules. The derivative of a
  constant is 0, and of x it is 1. The result is simplified as it is built.
- `to_text(expression)` returns the expression as text, with x written as
  `x`. A product binds tighter than a sum or difference, so `(x + 2) * 3` keeps
  its parentheses while `2 * x + 1` does not. A sum or difference on the right
  of a difference is parenthesized, as in `x - (1 - 2)`, and a negation's
  operand is parenthesized unless it is a number or a variable, as in `-(x + 1)`.

The expression passed to each function is left as it was. Evaluating and
printing take time linear in the number of nodes, and simplifying takes the
same time. A derivative can be larger than its expression.

---

Solution: [`expression_tree.mi`](expression_tree.mi) · Tests: [`expression_tree_test.mi`](expression_tree_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
