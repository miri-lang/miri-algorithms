# Next greater element in Miri

Write `next_greater_elements(items)`, which returns, for every element of a
list, the first element after it that is greater than it, or `None` when no
later element is greater. The answer for each element is the nearest greater
element to its right, not the largest one. The result has one entry per
element, in the order of the list; an empty list gives an empty result.

An element equal to the one being answered is not greater. The function works
for any element type that can be compared, and it must run in O(n) time:
scanning forward from every element, O(n^2), is too slow. The list passed in
is left as it was.

---

Solution: [`next_greater_element.mi`](next_greater_element.mi) · Tests: [`next_greater_element_test.mi`](next_greater_element_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
