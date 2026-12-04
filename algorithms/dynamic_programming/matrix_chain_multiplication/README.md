# Matrix chain multiplication in Miri

Write `matrix_chain_multiplication(dimensions)`, which finds the cheapest
order in which to multiply a chain of matrices. The problem is also called the
matrix chain ordering problem, or optimal parenthesization.

- The chain is given by its dimensions: matrix i (counting from 1) has
  `dimensions[i - 1]` rows and `dimensions[i]` columns, so n matrices take
  n + 1 dimensions. Multiplying a p by q matrix with a q by r matrix costs
  p * q * r scalar multiplications.
- Return a `ChainOrder` holding the fewest scalar multiplications, `cost`,
  and the order that achieves it, `parenthesization`: the matrices named
  `A1`, `A2`, ... and every product of two parts in parentheses, as in
  `((A1(A2A3))((A4A5)A6))`. A single matrix is written `A1` and costs nothing.
- Of several equally cheap orders, choose the one whose outermost split comes
  first, and the same inside each part.
- At least one matrix is required, and every dimension is positive; every
  cost on the way must fit in an `int`.
- Use dynamic programming over runs of the chain in O(n^3) time and O(n^2)
  space.
- The list passed in is left as it was.

---

Solution: [`matrix_chain_multiplication.mi`](matrix_chain_multiplication.mi) · Tests: [`matrix_chain_multiplication_test.mi`](matrix_chain_multiplication_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
