# Maximum product subarray in Miri

Write `maximum_product_subarray(items)`, which returns the largest product
of a contiguous run of a list of integers. It is the multiplicative cousin of
the maximum subarray sum, and is solved in one pass by keeping the largest
and the smallest product of a run ending at each element.

The run must hold at least one element. Negative numbers matter: two of them
multiply to a positive product, so the best run may contain an even number
of them; a zero ends every run through it. An empty list has no run: the
answer is `None`. Every product of a run is assumed to fit in an `int`.

The search makes one pass, in O(n) time and O(1) extra space. The list passed
in is left as it was.

---

Solution: [`maximum_product_subarray.mi`](maximum_product_subarray.mi) · Tests: [`maximum_product_subarray_test.mi`](maximum_product_subarray_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
