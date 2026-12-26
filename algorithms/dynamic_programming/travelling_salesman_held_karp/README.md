# Travelling salesman problem (Held–Karp) in Miri

Write `travelling_salesman_held_karp(distances)`, which finds the shortest
closed tour through all the cities: a salesman starts at city 0, visits every
other city exactly once and returns to city 0. The problem is also called the
travelling salesperson problem, and the Held–Karp method is a dynamic
programming method of Michael Held and Richard Karp. `distances[a][b]` is the length of
the leg from city `a` to city `b`. The matrix is square, one row and one
column per city, and it need not be symmetric.

- A leg may be missing: `None` in the matrix means there is no way from `a` to
  `b`. A tour may use only legs that are present.
- Return a `Tour`: its `length`, the sum of its legs including the leg back to
  city 0, and its `cities` in the order visited, starting with city 0. The
  tour returns from the last city to city 0, so city 0 is not listed again.
- When no tour exists, the answer is `None`.
- With one city the tour is just city 0 and its length is zero. With no
  cities the program stops. Entries on the diagonal are never used.
- Legs may be negative. When several tours share the shortest length, any one
  of them may be returned.
- Use dynamic programming over subsets of the other cities, in O(2^n * n^2)
  time and O(2^n * n) space for n cities.
- The matrix passed in is left as it was.

---

Solution: [`travelling_salesman_held_karp.mi`](travelling_salesman_held_karp.mi) · Tests: [`travelling_salesman_held_karp_test.mi`](travelling_salesman_held_karp_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
