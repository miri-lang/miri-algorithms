# Continued fractions in Miri

Write the tools of continued fractions, also called regular continued fractions, for
three jobs:

1. `continued_fraction(numerator, denominator)` gives the terms of a rational number
   `p/q` as the continued fraction `[a0; a1, ..., an]`, which stands for
   `a0 + 1/(a1 + 1/(... + 1/an))`. It uses Euclid's algorithm. The first term is the
   whole part rounded down, so `-7/3` is `[-3; 1, 2]`. The last term is at least 2
   when there is more than one term. A zero denominator is an error.
2. `square_root_expansion(n)` gives the continued fraction of the square root of a
   whole number `n` from 0 to 2^62 - 1. It is periodic: the result holds the leading
   term and the period, which repeats forever. `sqrt(2)` is `[1; 2, 2, 2, ...]`, with
   leading term 1 and period `[2]`. A perfect square has an empty period, so `sqrt(4)`
   is `[2]`. Use integer arithmetic only.
3. `convergents(terms)` gives the convergents of a list of terms: the fractions
   `p_k/q_k` made from the first k + 1 terms, each as a pair `(p_k, q_k)`, in lowest
   terms. The convergents of `415/93 = [4; 2, 6, 7]` are `4/1, 9/2, 58/13, 415/93`.
   The recurrence is `p_k = a_k p_(k-1) + p_(k-2)`, and likewise for the
   denominators.

For example, `sqrt(7)` is `[2; 1, 1, 1, 4, 1, 1, 1, 4, ...]`, with leading term 2 and
period `[1, 1, 1, 4]`.

Terms are `int`s. Every intermediate value of the square root must fit in an `int`,
which the bound on `n` ensures; a convergent whose numerator or denominator does
not fit stops the program.

---

Solution: [`continued_fractions.mi`](continued_fractions.mi) · Tests: [`continued_fractions_test.mi`](continued_fractions_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
