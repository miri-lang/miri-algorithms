# Necklace and bracelet counts in Miri

Write `necklace_count(length, colours)` and `bracelet_count(length, colours)`.
A necklace is a ring of `length` beads, each bead one of `colours` colours,
where two rings count as the same when one can be turned into the other by
rotating it. A bracelet is the same, except that the ring may also be turned
over. Both functions return how many different necklaces, or bracelets, there
are. Both are counted with Burnside's lemma, which averages over the
symmetries of the ring rather than listing the colourings:

- necklaces are (1 / n) times the sum, over each divisor d of n, of phi(d)
  times k to the power n / d, where n is `length`, k is `colours` and phi is
  Euler's totient;
- bracelets are the same sum, plus the colourings that each reflection of
  the ring leaves unchanged, divided by 2n.

For two colours the necklace counts are the sequence OEIS A000031 (1, 2, 3,
4, 6, 8, 14, 20, 36, 60, ...) and the bracelet counts are OEIS A000029 (1, 2,
3, 4, 6, 8, 13, 18, 30, 46, ...).

- An empty ring (`length` 0) has one arrangement, and so does a ring of a
  single colour, whatever its length.
- `length` must not be negative and `colours` must be at least 1; any other
  argument stops the program.
- The answers are optional: each is `None` when the count does not fit in an
  `int`. No intermediate value may overflow on the way to an answer that
  fits. With two colours the largest necklace count that fits is that of 69
  beads, and the largest bracelet count is that of 70 beads; 70 and 71 beads
  give `None`.

The cost is O(length) multiplications, since the sum runs over the divisors
of `length`, and the powers involved are bounded before they are computed.

---

Solution: [`necklace_count.mi`](necklace_count.mi) · Tests: [`necklace_count_test.mi`](necklace_count_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
