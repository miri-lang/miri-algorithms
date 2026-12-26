# Sudoku validator in Miri

A sudoku grid is nine rows of nine cells, divided into nine boxes of three rows
by three columns. Some cells hold a digit from 1 to 9 and the rest are empty.
A grid breaks the rules when some digit appears twice in one row, one column or
one box. Checking a grid is much cheaper than solving it. Write
`conflicting_cells(grid)` for the Miri programming language, a statically
typed, natively compiled programming language with first-class GPU programming.

The grid is a list of nine rows, each a list of nine integers: `0` is an empty
cell and `1` to `9` are digits. `conflicting_cells` returns `Result.Ok` with the
cells that share a digit with another cell in their row, column or box, as
`(row, column)` pairs in reading order, counting from zero. Both cells of every
clash are listed, so a digit repeated in a row gives two entries. An empty list
means the grid breaks no rule. Empty cells never clash with each other.

Two more functions are built on it. `is_valid(grid)` returns whether the grid
breaks no rule. `is_solved(grid)` returns whether it is valid and has no empty
cell. Both return the same errors as `conflicting_cells`.

A grid that cannot be checked returns `Result.Err` with a message. The grid
must have exactly nine rows, and each row exactly nine cells: a grid with eight
rows, or a row with eight cells, is an error whose message gives the count that
was found and the count expected. A cell holding a value outside 0 to 9, such
as `10` or `-1`, is an error that names the cell and the value. The input is
not changed.

Each cell is compared with the other cells in its row, column and box, which is
O(1) for a 9 by 9 grid, and the functions use O(1) space beyond the list they
return.

---

Solution: [`sudoku_validator.mi`](sudoku_validator.mi) · Tests: [`sudoku_validator_test.mi`](sudoku_validator_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
