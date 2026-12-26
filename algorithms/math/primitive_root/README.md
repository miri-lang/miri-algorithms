# Primitive root in Miri

Write two functions about primitive roots, also called generators of the
multiplicative group of integers modulo `m`.

- `least_primitive_root(modulus)` returns the least primitive root modulo
  `modulus`: a number `g` from 1 up to, not including, `modulus` whose powers
  reach every residue that shares no factor with `modulus`. It returns `None`
  when the modulus has no primitive root. Every prime has one, and the least
  root of the n-th prime is listed by OEIS A001918: 1, 2, 2, 3, 2, 2, 3, 2, 5, 2,
  and so on. For the modulus 2 the root is 1.
- `is_primitive_root(candidate, modulus)` returns whether `candidate` is a
  primitive root modulo `modulus`. A negative candidate stands for its
  non-negative remainder, and a candidate that shares a factor with the modulus
  is never a root.

The modulus must be at least 2; a smaller one stops the program. Every modulus
up to the largest `int` must work. A modulus has a primitive root exactly when
it is 2, 4, p^k or 2p^k for an odd prime p, and the functions must agree with
that: `least_primitive_root` returns `None` for every other modulus, such as 8.

The cost required is O(sqrt(modulus)) trial divisions to factor the modulus and
its totient, then a few modular powers for each candidate tried. A candidate is
a primitive root when its order is the totient of the modulus, which the
factors of the totient decide. Products of residues must not overflow.

---

Solution: [`primitive_root.mi`](primitive_root.mi) · Tests: [`primitive_root_test.mi`](primitive_root_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
