# Minimum ship capacity in Miri

Packages must be shipped in the order given, and the k-th package weighs
`weights[k]`. Each day the ship is loaded with the next packages in line, as
long as their total weight does not exceed its capacity, and sails. Write
`minimum_capacity(weights, days)`, which returns the least capacity with
which every package leaves within `days` days. This is the classic problem of
the capacity to ship packages within d days.

Every weight is positive and `days` must be at least one; a count of zero days
is refused when the function is called. With no packages the answer is zero.
The capacity can never be below the heaviest package, and the total weight
always suffices.

Solve it by binary search on the answer: write `least_satisfying(low, high,
satisfies)`, which returns the least value in `low` to `high` for which a
monotone predicate is true, and `days_needed(weights, capacity)`, which
counts the days a capacity needs when each day is loaded as fully as it can
be. The cost must be O(n log s) for n packages weighing s in all. The list
passed in is left as it was.

---

Solution: [`minimum_capacity.mi`](minimum_capacity.mi) · Tests: [`minimum_capacity_test.mi`](minimum_capacity_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
