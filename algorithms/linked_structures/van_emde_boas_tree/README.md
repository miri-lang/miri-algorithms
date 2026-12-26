# Van Emde Boas tree in Miri

Write `VanEmdeBoasTree`, a set of integers from a fixed universe `0` to
`u - 1`, where `u` is a power of two, `2^bits`. Also called a van Emde Boas
priority structure or vEB tree. Its operations take time proportional to the
logarithm of the logarithm of the universe, whatever the number of keys held.

- `VanEmdeBoasTree(bits)` creates an empty set over the universe of size
  `2^bits`. A `bits` below one stops the program.
- `universe()` returns the size of the universe, and `length()` the number of
  keys held.
- `insert(key)` adds a key. A key the set already holds is left as it is.
- `delete(key)` removes a key and answers whether the set held it.
- `contains(key)` answers whether a key is held.
- `minimum()` and `maximum()` return the least and greatest key held, or `None`
  when the set is empty.
- `successor(key)` returns the least held key greater than `key`, and
  `predecessor(key)` the greatest held key less than `key`. Each returns `None`
  when there is no such key. Either may be asked about a key that is not held.
- `is_valid()` answers whether the structure is consistent: each occupied
  cluster is recorded in the summary and no other cluster is, the keys of each
  cluster lie within the range its node covers, and the count of keys is right.

Any key outside the universe stops the program. Every operation takes
O(log log u) time, and the space used grows with the number of keys held rather
than with the size of the universe.

Split the universe into clusters of equal size, the smallest power of two whose
square is at least `u`. A key belongs to the cluster its quotient by that size
names, at the position its remainder names. A summary over the clusters records
which ones hold a key; the summary is itself a set of the same kind. Keeping
each set's least key apart from its clusters is what gives the recursion its
depth.

---

Solution: [`van_emde_boas_tree.mi`](van_emde_boas_tree.mi) · Tests: [`van_emde_boas_tree_test.mi`](van_emde_boas_tree_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
