# First bad version in Miri

Versions 1 to `n` of a product were released in order. One of them introduced
a fault, and every version after it is bad as well. Write
`first_bad_version(n, is_bad)`, where `is_bad` is a function that tests one
version and answers whether it is bad, and return the first bad version, or
`None` when none of the `n` versions is bad (including when `n` is zero). `n`
must not be negative.

Testing a version is expensive, so call `is_bad` as few times as possible:
never twice for the same version, never for a version outside 1 to `n`, and
at most ceil(log2(n + 1)) times in all. The search must not overflow for any
`n` up to the largest `int` less one.

---

Solution: [`first_bad_version.mi`](first_bad_version.mi) · Tests: [`first_bad_version_test.mi`](first_bad_version_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
