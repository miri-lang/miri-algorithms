# Majority element in Miri

Write `majority_element(items)`, which returns the element that occurs more
than half the time in a list, also called the majority vote problem. An
element is the majority when it occurs more than `n / 2` times in a list of n
elements; exactly half is not enough. Return it, or `None` when no element is
the majority. An empty list has no majority; a list of one element is its own
majority.

The list may be in any order and of any element type that can be compared for
equality, such as integers or strings. The function runs in O(n) time with
constant extra space (no map of counts, no sort), and leaves the list passed
in as it was.

---

Solution: [`majority_element.mi`](majority_element.mi) · Tests: [`majority_element_test.mi`](majority_element_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
