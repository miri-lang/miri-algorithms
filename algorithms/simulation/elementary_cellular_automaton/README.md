# Elementary cellular automaton in Miri

An elementary cellular automaton, also called a one-dimensional cellular
automaton, is a row of cells, each alive or dead, that changes in steps. In
each step every cell takes its next state from its own state and the states of
its two neighbours, all cells at once. There are eight such neighbourhoods, so
a rule is the choice of an outcome for each of them, and that choice is packed
into a number from 0 to 255 by Stephen Wolfram, who catalogued the rules in the
1980s. Rule 90 draws Sierpiński's triangle, rule 30 makes a pattern so irregular
that it was used as a random number source, and rule 110 is capable of universal
computation. Write the automaton for the Miri programming language, a
statically typed, natively compiled programming language with first-class GPU
programming.

The rule number is read in binary. Its bit at position `i` is the new state for
the neighbourhood whose left, centre and right cells, read as binary digits,
form `i`. So bit 7 is the outcome for `111`, and bit 0 the outcome for `000`.
Rule 30 is `00011110` in binary, which gives a live cell for `100`, `011`, `010`
and `001`, and a dead one for the other four.

A row is a list of booleans. The cells beyond its ends are handled by one of two
edge modes:

- `Dead`: the cells beyond the ends are always dead, so a pattern can grow
  outwards without limit.
- `Wrap`: the row is a ring, and the left neighbour of the first cell is the
  last cell, and the right neighbour of the last cell is the first.

The program provides:

- `step(row, rule, edge)`, which returns the row after one step.
- `history(first, rule, edge, generations)`, which returns `generations` rows:
  the first is `first`, and each later row is the step of the row before it.
  Zero generations gives no rows.

A rule outside 0 to 255 returns `Result.Err`, and so does a negative number of
generations. The row passed in is never changed.

The cost is O(w) time for each row of `w` cells, and O(g × w) time and space for
a history of `g` rows.

---

Solution: [`elementary_cellular_automaton.mi`](elementary_cellular_automaton.mi) · Tests: [`elementary_cellular_automaton_test.mi`](elementary_cellular_automaton_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
