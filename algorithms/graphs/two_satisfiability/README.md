# 2-satisfiability in Miri

A formula in 2-CNF is a conjunction of clauses, each the disjunction of two
literals, where a literal is a variable or its negation: for example
`(x0 or x1) and (not x0 or x2) and (not x1 or not x2)`. The 2-satisfiability
problem, 2-SAT for short, asks for values of the variables that make every
clause true, or for the fact that there are none. Solve it in linear time
with the implication graph: each clause `a or b` gives the edges
`not a → b` and `not b → a`, and the formula is unsatisfiable exactly when
some variable and its negation fall in the same strongly connected component.

Define two structs: `Literal`, with the fields `variable`, a variable number
counted from zero, and `negated`, which is `true` for the negation; and
`Clause`, with the fields `first` and `second`, the two literals of the
clause.

Write `satisfying_assignment(variable_count, clauses)`, which returns `None`
when no assignment satisfies every clause, and otherwise `Some` list of
`variable_count` booleans, the value of each variable, that makes every
clause true.

- A clause may repeat a literal, `x or x`, which forces `x` to be true.
- A clause `x or not x` is always true and constrains nothing.
- A variable that no clause constrains may take either value, and with no
  clauses every assignment is a solution. Zero variables and no clauses give
  `Some` empty list.
- Every literal names a variable below `variable_count`.

The solution runs in O(n + m) for `n` variables and `m` clauses.

---

Solution: [`two_satisfiability.mi`](two_satisfiability.mi) · Tests: [`two_satisfiability_test.mi`](two_satisfiability_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
