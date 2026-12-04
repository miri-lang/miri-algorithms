# Find a peak element in Miri

Write `find_peak_element(items)`, which returns the index of a peak: an
element that is not smaller than the element before it or the element after
it. The positions beyond either end of the list count as lower than every
element, so the first element is a peak when the second is not larger, and
the last is a peak when the one before it is not larger.

Every non-empty list has a peak. When it has several, return the index of any
one of them. Return `None` for an empty list. The function works for any
element type that can be compared, including lists with equal neighbours, and
must make O(log n) comparisons, so it cannot look at every element. The list
passed in is left as it was.

---

Solution: [`find_peak_element.mi`](find_peak_element.mi) · Tests: [`find_peak_element_test.mi`](find_peak_element_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
