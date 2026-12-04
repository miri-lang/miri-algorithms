# House robber in Miri

Houses stand in a row, each holding some value, and taking from two
neighbouring houses sets off an alarm. Write `house_robber(values)`, which
returns the largest total that can be taken from the list `values` without
taking two adjacent entries, and which entries make it up. This is also known
as the maximum sum of non-adjacent elements.

- Return a `Robbery` holding the `total` and the indexes of the `houses`
  taken, in ascending order.
- Taking nothing is allowed: a negative value is never taken, and an empty
  list gives a total of 0 and no houses.
- Of several choices with the largest total, return the one that leaves a
  house alone wherever leaving it is as good as taking it: for `[2, 4, 2]`,
  house 1 alone.
- The list passed in is left as it was. The sums must fit in an `int`.
- Use dynamic programming in O(n) time. The total alone needs only two
  running totals; naming the houses needs one decision per house, O(n).

---

Solution: [`house_robber.mi`](house_robber.mi) · Tests: [`house_robber_test.mi`](house_robber_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
