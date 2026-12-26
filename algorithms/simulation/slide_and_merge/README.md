# Slide and merge in Miri

The 2048 puzzle is played on a square board of numbered tiles. Each move slides
every tile as far as it can go in one direction, and tiles of equal value that
meet merge into one tile of twice the value, which scores that value. Write
`slide_row(row)` and `move_board(board, direction)` for the Miri programming
language, a statically typed, natively compiled programming language with
first-class GPU programming, to make one move.

A tile is a number, and 0 is an empty cell. A row moves toward the left. Its
tiles are closed up at the front, and each tile merges with the tile after it
when the two are equal. A tile merges at most once in a move, and merges are
taken from the front of the row, so `[2, 2, 2, 2]` becomes `[4, 4, 0, 0]` and
`[4, 4, 8, 0]` becomes `[8, 8, 0, 0]`. The row keeps its length, and the freed
cells at the back are 0. `slide_row` returns the new row and the points its merges scored.

`move_board` applies the same rule to a board, a list of rows of equal length, in
one of four directions: `Left`, `Right`, `Up` or `Down`. It returns `Result.Ok`
with the new board and the points scored over the whole move. A move that changes
nothing returns the same board with 0 points. It returns `Result.Err` with a
message when the rows differ in length or a tile is negative. The board it is given is not changed.

The cost is O(r × c) time for a board of r rows and c columns, and O(r × c) space
for the board returned.

---

Solution: [`slide_and_merge.mi`](slide_and_merge.mi) · Tests: [`slide_and_merge_test.mi`](slide_and_merge_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
