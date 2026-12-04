# Count inversions in Miri

Write a function that counts the inversions of a list: the pairs of positions
whose elements are out of order. The count measures how far a list is from
sorted, and is the number of swaps of neighbours a bubble sort would make.

`count_inversions(items)` returns the number of pairs of positions i < j with
`items[i] > items[j]`. A list in ascending order has none; n distinct elements
in descending order have n(n - 1) / 2. Equal elements are not out of order. An
empty list and a single element have no inversions. It works for any element
type that can be compared, and leaves the list passed in as it was.

The cost must be O(n log n) time, by counting during a merge sort, not the
O(n^2) of checking every pair.

---

Solution: [`count_inversions.mi`](count_inversions.mi) · Tests: [`count_inversions_test.mi`](count_inversions_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
