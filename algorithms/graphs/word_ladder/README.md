# Word ladder in Miri

Turn one word into another by changing one letter at a time, every word on
the way taken from a dictionary, in as few steps as possible: the word ladder
puzzle, also known as doublets or word golf. "cold" becomes "warm" through
"cord", "card" and "ward".

Write `shortest_ladder(start, goal, dictionary)`, where `start` and `goal` are
`String` values and `dictionary` is a list of them. It returns a shortest
ladder: a list of words that begins with `start` and ends with `goal`, in
which each word differs from the one before it in exactly one character
position, and every word after `start` is in the dictionary. It returns
`None` when no ladder exists.

- `start` need not be in the dictionary; `goal` must be, unless it equals
  `start`, whose ladder is the one word `start`.
- Words of a different length from `start` can never be on a ladder.
- Positions count characters, so a letter outside ASCII is one position.
- A dictionary may list a word more than once.
- Of several shortest ladders, any one may be returned.

For a dictionary of `n` words of length `L`, the search must take
O(n × L²) time: it may not compare every pair of words.

---

Solution: [`word_ladder.mi`](word_ladder.mi) · Tests: [`word_ladder_test.mi`](word_ladder_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
