# Spreadsheet column names in Miri

Also called Excel column names, or bijective base-26 numbering. Write the two
conversions between a column number and the name a spreadsheet gives it.

The names run A to Z, then AA to AZ, BA and so on, up to XFD, the last column
of a spreadsheet. A is 1, Z is 26, AA is 27, ZZ is 702, AAA is 703 and XFD is
16384. There is no zero letter, so the numbering is bijective: each name
stands for exactly one number, and each number has exactly one name.

- `column_name(number)` returns the name of column `number`, counted from 1,
  as `Some(name)`. A number below 1 names no column, so the result is `None`.
- `column_number(name)` returns the number of the column called `name` as
  `Some(number)`. Letters may be in either case. An empty name, a name with
  any character that is not a letter from A to Z, and a name longer than
  thirteen letters, whose number does not fit in an int, all give `None`.

Every column number from 1 to 20000 must survive a round trip: its name read
back gives the number again.

Neither function changes its argument. Names are built from the letters, the
least significant one last.

The cost must be O(log n) to name column n, and O(k) to read a name of k
letters.

---

Solution: [`spreadsheet_column_names.mi`](spreadsheet_column_names.mi) · Tests: [`spreadsheet_column_names_test.mi`](spreadsheet_column_names_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
