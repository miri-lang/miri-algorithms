# Look-and-say sequence in Miri

Write `look_and_say_terms(count, seed)`, which returns the first `count`
terms of the look-and-say sequence, also called Conway's look-and-say
sequence, beginning with `seed`, the first term. `seed` defaults to "1".
Each term describes the one before it: read the previous term from left to
right and, for each run of equal digits, write the length of the run followed
by the digit. From "1" the terms are "1", "11" (one 1), "21" (two 1s),
"1211" (one 2 and one 1), "111221", and so on, the sequence of OEIS A005150.

Also write `next_term(term)`, which returns the term that describes `term`.

- A run may be longer than nine digits, and its length is then written in
  full: ten 1s are described as "101".
- The seed must be a non-empty string of the digits 0 to 9. Any other seed
  has no terms, and the answer is `None`. `next_term` answers `None` for a
  term of that kind too.
- A count of zero or less gives an empty list of terms.
- The lengths of the terms from "1" are those of OEIS A005341: 1, 2, 2, 4, 6,
  6, 8, 10, 14, 20, and so on.

The cost is linear in the length of the terms produced.

---

Solution: [`look_and_say.mi`](look_and_say.mi) · Tests: [`look_and_say_test.mi`](look_and_say_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
