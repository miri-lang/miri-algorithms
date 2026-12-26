# Minesweeper counts in Miri

In Minesweeper a field hides some mines, and each cell that is not a mine shows
how many mines touch it. Two cells touch when they are neighbours across, up,
down or on a diagonal, so a cell has up to eight neighbours. Computing those
counts for a field of known mines is the core of the game, and it is a grid
problem that comes up whenever every cell needs a value from the cells around
it. Write `mine_counts(mines)` for the Miri programming language, a statically
typed, natively compiled programming language with first-class GPU programming.

The field is a list of rows of booleans, where `true` is a mine. The field may
have any shape: square, wider than it is high, higher than it is wide, a single
row or a single column. The function returns `Result.Ok` with a field of the same
shape whose squares are an enum with two kinds: `Mine` for a cell that holds a
mine, and `Clear(n)` for any other cell, where `n` is the number of mines among its
neighbours. A cell on an edge or in a corner has fewer neighbours, because the
cells beyond the edge do not exist and are never counted. A mine cell shows
`Mine`, even when every neighbour is a mine. An empty field gives an empty
result, and a field whose rows have different lengths returns `Result.Err` with
the message `"row R has C cells, expected N"`, where `R` is the first row whose
length differs from the length of row 0, `C` is its length and `N` is the length
of row 0. The input is not changed.

The task also asks for `render(field)`, which shows the finished field as text:
one line per row, `*` for a mine, `.` for a clear cell with no mines around it,
and the digit for any other count. Lines are separated by newlines, with none
after the last, and an empty field renders as an empty string.

For example, the field with mines at the top left and in the third row, second
column, renders as

```
*1..
221.
1*1.
111.
```

The published answer to this field writes `0` where the rendering writes `.`.

Each cell looks at its own neighbours, which takes O(rows × columns) time for
the whole field, and the result takes O(rows × columns) space.

---

Solution: [`minesweeper_counts.mi`](minesweeper_counts.mi) · Tests: [`minesweeper_counts_test.mi`](minesweeper_counts_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
