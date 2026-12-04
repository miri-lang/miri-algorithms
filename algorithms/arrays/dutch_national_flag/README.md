# Dutch national flag partition in Miri

Write `dutch_national_flag(items, pivot)`, Dijkstra's three-way partition,
also called the Dutch national flag problem after the three bands of the
flag. It returns the elements of `items` rearranged into three bands: every
element smaller than `pivot`, then every element equal to it, then every
larger one. Sorting a list of 0s, 1s and 2s around the pivot 1 is the classic
case.

- The pivot need not occur in the list; its band is then empty.
- The order of the elements within a band is not specified.
- An empty list stays empty.

It works for any element type that can be compared. It makes one pass over
the list, O(n) time with at most n swaps, and uses constant space beyond the
returned list. The list passed in is left as it was.

---

Solution: [`dutch_national_flag.mi`](dutch_national_flag.mi) · Tests: [`dutch_national_flag_test.mi`](dutch_national_flag_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
