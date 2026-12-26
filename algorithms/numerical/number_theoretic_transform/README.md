# Number-theoretic transform in Miri

The number-theoretic transform, or NTT, is the discrete Fourier transform carried
out over the integers modulo a prime instead of over the complex numbers. It has
the same `O(n log n)` recursive structure as the fast Fourier transform, but its
arithmetic is exact, so it is the usual way to multiply polynomials with integer
coefficients without any rounding.

The modulus is `998244353 = 119 * 2^23 + 1`, a prime whose multiplicative group
has elements of every power-of-two order up to `2^23`. The number 3 is a
primitive root modulo it. A transform of length `n` uses the root of unity
`3^((p - 1) / n)`, and the inverse transform uses its inverse and divides by `n`.

Write these functions, with every value an `int`:

- `ntt(values)` returns the transform of `values` modulo `998244353`, as a list of
  residues in `[0, 998244353)`. Negative inputs are read as their residues.
- `inverse_ntt(spectrum)` returns the sequence whose transform is `spectrum`.
- `multiply_polynomials(first, second)` returns the product of two polynomials
  with coefficients listed from the constant term up, reduced modulo
  `998244353`. The product has `first.length() + second.length() - 1` entries. A
  polynomial with no terms gives the empty product.

A sequence whose length is not a power of two is padded with zeros to the next
power of two before the transform, so the spectrum has that length. The longest
transform is `2^23` values; a longer one stops the program. The empty sequence
has the empty spectrum. The arguments are not changed.

The product of two residues is below `10^18`, so every intermediate value fits in
an `int`. The coefficients are exact modulo the prime, which is the true
coefficient whenever that coefficient lies in `[0, 998244353)`.

---

Solution: [`number_theoretic_transform.mi`](number_theoretic_transform.mi) · Tests: [`number_theoretic_transform_test.mi`](number_theoretic_transform_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
