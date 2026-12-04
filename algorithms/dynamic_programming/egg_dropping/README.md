# Egg dropping in Miri

Write `egg_dropping(eggs, floors)`, which returns the fewest drops that always
suffice to find, in a building of `floors` floors, the highest floor from
which an egg survives a fall, with `eggs` eggs to spend. The problem is also
called the egg drop puzzle; with two eggs and a hundred floors the answer is
14.

- An egg that survives a drop can be dropped again; one that breaks is lost.
  It may be that every floor breaks an egg, or that none does.
- At least one egg is required, and the number of floors is zero or more; no
  floors need no drop.
- The answer must be correct for every `int` count of floors and of eggs:
  with enough eggs the search becomes a binary search, and no count of floors
  an `int` holds needs more than 63 drops.
- Use dynamic programming over the number of drops, and keep only one row of
  the table: O(e) space, not a table over eggs and floors.

---

Solution: [`egg_dropping.mi`](egg_dropping.mi) · Tests: [`egg_dropping_test.mi`](egg_dropping_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
