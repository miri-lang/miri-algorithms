# Multiset in Miri

Write `Multiset<T>`, also called a bag: a collection like a set, except that
it remembers how many times each element was added. Elements are any type
that can be hashed and compared for equality. Keep one count per distinct
element, not a copy of every element added.

- `add(element)` adds one copy; `add_copies(element, copies)` adds several,
  and adding zero copies changes nothing. A negative number of copies is a
  programming error and stops the program.
- `remove(element)` removes one copy and returns whether there was one to
  remove.
- `remove_all(element)` removes every copy and returns how many there were.
- `count(element)` returns the number of copies held, zero for an element
  never added or fully removed.
- `length()` counts every copy, `distinct_count()` counts distinct elements,
  and `is_empty()` reports whether no copy is held.
- `distinct_elements()` returns each element held once, in no particular
  order.

Each operation on a single element takes O(1) expected time, and the space
used depends only on the number of distinct elements.

---

Solution: [`multiset.mi`](multiset.mi) · Tests: [`multiset_test.mi`](multiset_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
