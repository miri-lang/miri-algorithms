# Karatsuba multiplication in Miri

Write `karatsuba_multiply(first, second)`, the product of two non-negative whole
numbers, each given as a list of decimal digits with the least significant digit
first, so `[5, 1]` is 15. The numbers may be hundreds of digits long.

Use Karatsuba's method, also called Karatsuba multiplication: split each number into
a high half and a low half, and get the product from three products of half-size
numbers rather than four. Below 32 digits in the shorter number, multiply digit by
digit instead.

- The result is a digit list with no high zeros. A zero product is the empty list.
- Each digit of the arguments is from 0 to 9. The arguments may have high zeros, and
  an empty argument gives zero.
- The arguments are not changed.

The cost is O(n^1.585) digit products for n-digit numbers.

---

Solution: [`karatsuba_multiplication.mi`](karatsuba_multiplication.mi) · Tests: [`karatsuba_multiplication_test.mi`](karatsuba_multiplication_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
