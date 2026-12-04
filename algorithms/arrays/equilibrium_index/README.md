# Equilibrium index in Miri

Write `equilibrium_index(items)`, which returns the first index of a list of
integers at which the elements before it add up to the same as the elements
after it. Such an index is also called a balance point or pivot index.

The element at the index belongs to neither side, and a side with no
elements sums to zero: in a one-element list, index 0 balances. When several
indices balance, return the first; when none does, or the list is empty,
return `None`. The list may hold negative numbers and zero.

The search takes O(n) time and O(1) extra space. The list passed in is left
as it was.

---

Solution: [`equilibrium_index.mi`](equilibrium_index.mi) · Tests: [`equilibrium_index_test.mi`](equilibrium_index_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
