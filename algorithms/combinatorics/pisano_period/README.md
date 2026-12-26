# Pisano period in Miri

Write `pisano_period(modulus)` and `fibonacci_mod(n, modulus)`. The Pisano
period, also called the period of the Fibonacci numbers modulo m, is the
length of the repeat when the Fibonacci numbers are reduced modulo `modulus`:
the least k above zero for which F(k) and F(k + 1) are 0 and 1 modulo
`modulus`. Here F(0) = 0 and F(1) = 1, and F(n) = F(n − 1) + F(n − 2).

- `pisano_period(modulus)` returns that period. Its first values, for moduli 1
  to 30, are the sequence of OEIS A001175: 1, 3, 8, 6, 20, 24, 16, 12, 24, 60,
  10, 24, 28, 48, 40, 24, 36, 24, 18, 60, and so on.
- `fibonacci_mod(n, modulus)` returns F(n) reduced modulo `modulus`, for an
  index `n` as large as an `int` allows. Use the period: the residues repeat
  every period, so only F(n mod period) is needed. F(10^18) modulo 10 is
  therefore 5, since the period of 10 is 60 and 10^18 is 40 modulo 60.
- The modulus must be at least 1; a smaller modulus stops the program. A
  negative index stops the program too.
- The period of any modulus is at most six times the modulus, so the search
  always ends.

The cost is O(modulus) steps for either function, since the search for the
period takes at most 6 × modulus steps.

---

Solution: [`pisano_period.mi`](pisano_period.mi) · Tests: [`pisano_period_test.mi`](pisano_period_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
