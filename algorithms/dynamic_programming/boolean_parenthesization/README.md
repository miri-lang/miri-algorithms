# Boolean parenthesization in Miri

Write `count_true_parenthesizations(expression)`, which counts the ways to
group a boolean expression so that it evaluates to true. The problem is also
called counting the parenthesizations of a boolean expression.

- The expression is a string that alternates operands and operators, starting
  and ending with an operand. An operand is `T` (true) or `F` (false); an
  operator is `&` (and), `|` (or) or `^` (exclusive or). Examples: `T`,
  `T&F`, `T|T&F^T`.
- The operators have no precedence: a grouping is a choice of which operator
  is applied last, recursively for each part. `T|T&F^T` has four groupings
  that evaluate to true.
- Return the number of groupings that evaluate to true, modulo 1000000007,
  since the count grows exponentially with the length of the expression.
- An empty expression, one with an even number of symbols, or a symbol that is
  not an operand or operator stops the program.
- Use dynamic programming over ranges of operands, counting the true and the
  false groupings of each range, in O(n^3) time and O(n^2) space for n operands.

---

Solution: [`boolean_parenthesization.mi`](boolean_parenthesization.mi) · Tests: [`boolean_parenthesization_test.mi`](boolean_parenthesization_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
