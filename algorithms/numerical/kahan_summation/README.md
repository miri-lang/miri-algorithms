# Kahan summation in Miri

Kahan summation, also called compensated summation, adds a list of floating-point
numbers with far less rounding error than plain addition. A float holds a fixed
number of digits, so adding a small value to a large running sum drops the low
digits of the small value. Plain summation loses them for good. Kahan's method
keeps the lost part in a separate compensation term and feeds it into the next
addition, so the error stays bounded as the list grows. Neumaier's variant,
also called the improved Kahan–Babuška method, handles the case where the
value added is larger than the running sum, which plain Kahan summation can
get wrong.

Write `naive_sum`, `kahan_sum` and `neumaier_sum` for the Miri programming
language, a statically typed, natively compiled programming language with
first-class GPU programming. Each takes a list of floats and returns their sum
as a float. `naive_sum` adds from left to right, as a loop would. `kahan_sum`
keeps a compensation term, and `neumaier_sum` keeps one as well but chooses,
at each addition, which of the two operands' lost digits to recover. The sum of
no values is zero, and the sum of one value is that value.

The difference shows on long lists. A million copies of `0.1` sum to about
`100000.0000013` by plain addition, and to `100000.0` to within a rounding by
Kahan's method. A list that mixes a very large value with small ones loses the
small ones in plain addition; both compensated methods recover them. Where a
value is much larger than the running sum, `neumaier_sum` also recovers small
terms that `kahan_sum` drops: the list `1.0, 1e100, 1.0, -1e100` sums to `2.0`
with Neumaier's method and to `0.0` with Kahan's.

Each method runs in O(n) time for `n` values and uses O(1) space beyond the
list. The list is not changed.

---

Solution: [`kahan_summation.mi`](kahan_summation.mi) · Tests: [`kahan_summation_test.mi`](kahan_summation_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
