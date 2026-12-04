# The Josephus problem in Miri

`n` people stand in a circle, numbered 1 to `n`. Starting the count at
person 1, every `k`-th person still standing leaves the circle, and the
counting goes on from the next one, until a single person is left. Write
`josephus_survivor(n, k)`, which returns the number of that last person, the
survivor of what is also called the Josephus permutation or counting-out game.

Both `n` and `k` must be positive. A `k` larger than the circle simply wraps
around it, and any `k` that fits in an `int` must be answered without
overflow. Do not simulate the circle: use the recurrence
J(1) = 0, J(m) = (J(m − 1) + k) mod m, which numbers the people from 0, for a
cost of O(n) time and constant extra space.

---

Solution: [`josephus_problem.mi`](josephus_problem.mi) · Tests: [`josephus_problem_test.mi`](josephus_problem_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
