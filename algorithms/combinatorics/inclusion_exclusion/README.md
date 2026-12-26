# Inclusion-exclusion in Miri

Count the integers from 1 to a limit that are divisible by at least one number
of a list, by the inclusion-exclusion principle. Also called the principle of
inclusion and exclusion. Write `count_divisible_by_any(numbers, limit)`, which
returns that count.

- A number is counted once however many of the list's numbers divide it. The
  count is a signed sum over the non-empty subsets S of the list: each subset
  adds floor(limit / lcm(S)) when it has an odd number of members, and takes it
  away when it has an even number, because the multiples of every member of S
  are the multiples of lcm(S).
- A subset whose least common multiple is above `limit` has no multiples up to
  `limit`, and neither has any subset that contains it, so such subsets add
  nothing to the count. For instance, `count_divisible_by_any([4294967296,
  4294967295], 9223372036854775807)` is 4294967295, although the two divisors
  have a least common multiple that does not fit in an `int`.
- Duplicates in the list change nothing. A 1 in the list covers every integer,
  so `count_divisible_by_any([1, 7, 12], 50)` is 50.
- An empty list covers nothing, and so does a limit of 0. A divisor larger than
  the limit covers nothing. `limit` must not be negative, and every number in
  the list must be at least 1: a smaller one stops the program.
- The answer is exact even where the intermediate sums are larger than an
  `int`: the count up to 15 * 47# = 9223346738827371150 is 7944030798352491150.
- Leave the caller's list unchanged.
- Cost: O(2^m) subsets for m numbers in the worst case, fewer where the search
  is pruned; O(m) of recursion depth.

---

Solution: [`inclusion_exclusion.mi`](inclusion_exclusion.mi) · Tests: [`inclusion_exclusion_test.mi`](inclusion_exclusion_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
