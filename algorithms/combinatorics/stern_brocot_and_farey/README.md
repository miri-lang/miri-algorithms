# Farey sequences and the Stern-Brocot tree in Miri

Write two linked constructions for the fractions in lowest terms.

- `farey_sequence(order)`, which returns the Farey sequence of order `order`:
  every fraction p/q with 0 <= p <= q <= `order` and q at least 1, in lowest
  terms, in increasing order, from 0/1 to 1/1. The Farey sequence of order 5
  is 0/1, 1/5, 1/4, 1/3, 2/5, 1/2, 3/5, 2/3, 3/4, 4/5, 1/1. Build it from its
  neighbours, not by sorting: if a/b and c/d are neighbours, the term after
  c/d is (k·c − a)/(k·d − b), where k is the whole part of (order + b)/d.
  Its length is OEIS A005728, 2, 3, 5, 7, 11, 13, 19, 23, 29, 33, ... for
  orders 1, 2, 3, and so on.
- `path_to(numerator, denominator)` and `fraction_at(path)`, for the
  Stern-Brocot tree, found independently by Moritz Stern and Achille Brocot,
  which holds every positive fraction exactly once. Its root is 1/1. A node's two children lie between its nearest ancestors above and below
  it, and each child is the mediant of those bounds, (a + c)/(b + d). The path
  to a fraction is the list of moves from the root, each `Left` (to the smaller
  child) or `Right` (to the larger), and the moves end at that fraction.
  `path_to` takes any positive numerator and denominator, and a fraction not
  in lowest terms has the path of its reduced form. `fraction_at` takes a path
  and returns the fraction at its end, so it undoes `path_to`. The path of 1/1
  is empty, and the path of 3/2 is `Right` then `Left`.

Every path names one positive fraction in lowest terms, and the paths of up to
eight moves all name different fractions.

- `order` must be at least 1; a smaller order stops the program.
- `numerator` and `denominator` must be at least 1 in `path_to`.

The Farey sequence costs O(|F_n|) steps, which is about 3n²/π² terms for order
n. A path costs one step per move, so O(p + q) for p/q: the sum of the terms
of its continued fraction, less one.

---

Solution: [`stern_brocot_and_farey.mi`](stern_brocot_and_farey.mi) · Tests: [`stern_brocot_and_farey_test.mi`](stern_brocot_and_farey_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
