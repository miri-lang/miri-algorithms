# River crossing in Miri

The river-crossing puzzle, also called the wolf, goat and cabbage problem, asks
how a farmer can take three things across a river in a boat that carries him and
at most one of them. Left together on a bank without the farmer, the wolf eats
the goat and the goat eats the cabbage. Write `shortest_crossings()` for the Miri
programming language, a statically typed, natively compiled programming language
with first-class GPU programming, to find the shortest safe sequence of crossings.

Each crossing is either the farmer rowing alone, `Alone`, or the farmer rowing
with one passenger, `With(Passenger)`. The passenger must be on the bank the
farmer leaves. A sequence is safe when no pair that eats another is left on a
bank away from the farmer, after any crossing.

The function returns `Some` of the list of crossings, in order, that moves all
four from the near bank to the far bank. The list is the shortest such list, so
no safe sequence of fewer crossings exists. It returns `None` when no safe
sequence exists, which the rules of the classic puzzle never produce.

The river has sixteen possible arrangements of the four, so the search is small.
The cost is O(s) for the s safe arrangements reachable from the start, each with
at most four crossings tried.

---

Solution: [`river_crossing.mi`](river_crossing.mi) · Tests: [`river_crossing_test.mi`](river_crossing_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
