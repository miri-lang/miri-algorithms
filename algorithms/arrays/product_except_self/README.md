# Product of array except self in Miri

Write `product_except_self(items)`: given a list of integers, return a list of
the same length whose element at each index is the product of every element
of the input except the one at that index. Division is not allowed, so the
input may hold zeros.

The product of no elements is one: a single-element list gives `[1]`, and an
empty list gives an empty list. With one zero in the input, only its position
gets a non-zero product; with two or more, every product is zero. Every
product is assumed to fit in an `int`.

The solution takes O(n) time and O(1) extra space beyond the list it returns,
and leaves the list passed in as it was.

---

Solution: [`product_except_self.mi`](product_except_self.mi) · Tests: [`product_except_self_test.mi`](product_except_self_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
