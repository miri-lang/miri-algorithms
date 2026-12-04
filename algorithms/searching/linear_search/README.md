# Linear search in Miri

Write two functions that scan a list from the front, also called a sequential
search. The list may be in any order.

- `linear_search(items, target)` returns the index of the first element equal
  to `target`, or `None` when the list does not hold it.
- `find_index(items, matches)` takes a predicate, a function from an element
  to `bool`, and returns the index of the first element for which it is true,
  or `None` when it is true for none. The predicate is called on the elements
  in order and never again once it has matched.

Both work for any element type; `linear_search` needs only equality. An empty
list holds nothing. Each makes at most n comparisons or predicate calls for a
list of n elements, and uses constant extra space. The list passed in is left
as it was.

---

Solution: [`linear_search.mi`](linear_search.mi) · Tests: [`linear_search_test.mi`](linear_search_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
