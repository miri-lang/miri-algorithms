# Egyptian fractions in Miri

An Egyptian fraction writes a fraction as a sum of distinct unit fractions,
fractions with numerator one: 2/3 = 1/2 + 1/6. The greedy method of
Fibonacci and Sylvester finds one for any fraction by taking, again and
again, the largest unit fraction that is no larger than what is still left.

Write `egyptian_fraction(numerator, denominator)`, returning the
denominators of the unit fractions the greedy method writes
`numerator / denominator` as, in increasing order: `[2, 6]` for 2/3.

- Numerator and denominator are both at least one, and the fraction is no
  greater than one; the program stops otherwise. One itself is `[1]`.
- The fraction need not be in lowest terms: 6/14 expands as 3/7 does, to
  `[3, 11, 231]`.
- A unit fraction expands to itself: 1/7 is `[7]`.
- The denominators grow very fast (4/13 is `[4, 18, 468]`, and 5/121 needs a
  denominator of 25 digits). Return `None` when a denominator of the
  expansion, or of the fraction still left along the way, is larger than
  the largest int.
- Every step makes the numerator of what is left smaller, so n/d takes at
  most n steps.

---

Solution: [`egyptian_fraction.mi`](egyptian_fraction.mi) · Tests: [`egyptian_fraction_test.mi`](egyptian_fraction_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
