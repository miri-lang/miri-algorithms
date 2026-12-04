# Maximum subarray in Miri

Write `maximum_subarray(items)`, which finds the contiguous run of a list of
integers with the largest sum, and says where it lies. The task is also
called the maximum subarray sum or largest sum contiguous subarray problem;
the linear-time solution is Kadane's algorithm.

The answer is a `Subarray` with three fields: `sum`, and the half-open range
`start` up to, but not including, `end`. The run must hold at least one
element, so a list of negative numbers answers with its largest element. An
empty list has no run: the answer is `None`.

Several runs may share the largest sum. Return the one that ends first, and
of those ending there, the shortest: zeros at the front of a run add nothing
and are left out.

The search makes one pass, in O(n) time and O(1) extra space. The list passed
in is left as it was.

---

Solution: [`maximum_subarray.mi`](maximum_subarray.mi) · Tests: [`maximum_subarray_test.mi`](maximum_subarray_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
