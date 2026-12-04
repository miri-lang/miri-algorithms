# Top k frequent elements in Miri

Write `top_k_frequent(items, k)`, which returns the `k` values that occur most
often in a list, the most frequent first. Count the values with a map, then
order the distinct values by their counts without a comparison sort: since no
count exceeds the length of the list, a bucket per count does it in linear
time.

- Values that occur equally often keep the order in which they first appear
  in the list, so the answer is fully determined: for `[5, 3, 3, 5, 8, 8]` and
  `k` = 2 it is `[5, 3]`.
- When `k` exceeds the number of distinct values, every distinct value is
  returned; when `k` is zero or negative, or the list is empty, the answer is
  an empty list.
- It works for any element type that can be a map key.
- The list passed in is left as it was.

The cost is O(n) time on average and O(n) extra space.

---

Solution: [`top_k_frequent.mi`](top_k_frequent.mi) · Tests: [`top_k_frequent_test.mi`](top_k_frequent_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
