# Sparse matrix in Miri

A sparse matrix is one where most cells are zero. Storing only the nonzero cells
keeps the cost in proportion to the cells that carry information, not to the
size of the matrix. Also called a sparse array. Large systems of equations, graph
adjacency matrices and finite-element meshes are usually sparse.

Write a `SparseMatrix` class for the Miri programming language, a statically
typed, natively compiled programming language with first-class GPU programming.
It has these operations:

- `SparseMatrix.from_dense(dense)` builds the sparse form of a dense matrix,
  given as a list of rows. Every row must have the same length.
- `to_dense()` returns the matrix as a list of rows with the zeros written out.
- `rows()` and `columns()` return the shape.
- `get(row, column)` returns a cell, which is zero when it was never set.
- `set(row, column, value)` sets a cell. Setting a cell to zero removes it from
  storage, so only nonzero cells are stored.
- `nonzeros()` returns the number of stored cells.
- `add(other)` returns the sum of two matrices of the same shape.
- `multiply(other)` returns the product, when the columns of this matrix equal
  the rows of `other`.

Cells are keyed by their row and column, both counted from zero. A cell outside
the matrix stops the program. A negative size stops the program, and so does a
ragged list passed to `from_dense`. A dimension mismatch in `add` or `multiply`
is a `Result.Err` with a message naming the sizes. Neither operand of `add` or
`multiply` is changed.

An addition visits the stored cells of both matrices, so it takes time in
proportion to the number of nonzero cells. A multiplication pairs each stored
cell of the left matrix with each stored cell of the right matrix in the matching
row, so it takes O(a · b) time where `a` and `b` are the numbers of nonzero cells
of the two matrices. Storage is O(nonzeros).

---

Solution: [`sparse_matrix.mi`](sparse_matrix.mi) · Tests: [`sparse_matrix_test.mi`](sparse_matrix_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
