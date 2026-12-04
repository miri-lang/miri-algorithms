# Digit sum and digital root in Miri

Write two functions over integers. The digital root is also called the
repeated digital sum; the rule that computes it at once is known as casting
out nines.

- `digit_sum(n)` returns the sum of the decimal digits of `n`, ignoring its
  sign: `digit_sum(12345)` is 15 and `digit_sum(-12345)` is 15 as well. The
  digit sum of 0 is 0.
- `digital_root(n)` returns the single digit reached by replacing a number by
  its digit sum until one digit is left, again ignoring the sign:
  65536 gives 25, then 7. The digital root of 0 is 0; for any other number it
  is between 1 and 9.

`digital_root` must not repeat the digit sum: it takes constant time, using
the fact that a number and its digit sum leave the same remainder mod 9.
`digit_sum` takes time proportional to the number of digits. Both are correct
for every integer, including the most negative one, whose absolute value is
not itself an integer.

---

Solution: [`digit_sum_and_digital_root.mi`](digit_sum_and_digital_root.mi) · Tests: [`digit_sum_and_digital_root_test.mi`](digit_sum_and_digital_root_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
