# Fast Fourier transform in Miri

The fast Fourier transform, or FFT, computes the discrete Fourier transform of a
sequence of complex numbers in `O(n log n)` steps, where summing every term
directly takes `O(n^2)`. The Cooley-Tukey radix-2 method is the one usually
meant by the name. Its best-known use is multiplying polynomials, which it does
by turning the coefficients into values, multiplying those pointwise, and
turning the result back.

A sequence of length `n` has transform `X_k = sum over j of x_j e^(-2 pi i j k / n)`
for `k` from `0` to `n - 1`. The inverse transform uses the opposite turn and
divides by `n`.

The standard library has no complex number type, so the file defines a `Complex`
struct with a real part `re` and an imaginary part `im`, and the functions
`complex_add`, `complex_subtract`, `complex_multiply` and `from_polar`. A struct
holds data only, so these are free functions rather than operators;
`from_polar(magnitude, angle)` gives the number at a magnitude and an angle in
radians.

Write these functions:

- `fourier_transform(values)` returns the transform of a `[Complex]`.
- `inverse_fourier_transform(spectrum)` returns the sequence whose transform is
  `spectrum`.
- `multiply_polynomials(first, second)` returns the product of two polynomials
  with `int` coefficients, constant term first, rounded to the nearest integer.
  The product has `first.length() + second.length() - 1` coefficients, and a
  polynomial with no terms gives the empty product.

A sequence whose length is not a power of two is padded with zeros at the end to
the next power of two before it is transformed, so the spectrum has that padded
length; for example three values give a spectrum of four. The empty sequence has
the empty spectrum. The arguments are not changed.

The transform is computed in floating point, so its values are correct up to
rounding. The product's rounding recovers the exact integer coefficients while
they stay below about `10^12` in size.

---

Solution: [`fast_fourier_transform.mi`](fast_fourier_transform.mi) · Tests: [`fast_fourier_transform_test.mi`](fast_fourier_transform_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
