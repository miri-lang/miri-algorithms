# Rotate a list in Miri

Write `rotate_list(items, k)`, which returns the elements of `items` rotated
right by `k` positions, also called a circular shift: the element at index i
moves to index (i + k) mod n, so the last `k` elements come to the front.

- A negative `k` rotates left by `-k` positions.
- A `k` of n or more wraps around: rotating by n, or by any multiple of it,
  gives the list back unchanged.
- An empty list stays empty, whatever `k` is.

It works for any element type. Use the three-reversal method: reverse the
whole list, then the first part and the rest separately. It takes O(n) time
and constant space beyond the returned list. The list passed in is left as
it was.

---

Solution: [`rotate_list.mi`](rotate_list.mi) · Tests: [`rotate_list_test.mi`](rotate_list_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
