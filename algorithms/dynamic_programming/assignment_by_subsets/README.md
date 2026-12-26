# Minimum-cost assignment in Miri

Write `assignment_by_subsets(costs)`, the minimum-cost assignment of n workers
to n jobs, also called the assignment problem. Worker `w` costs
`costs[w][j]` to do job `j`. Give every worker exactly one job and every job to
exactly one worker so that the total cost is as small as possible. Return an
`Assignment`: the `cost` of the best assignment and `jobs`, where `jobs[w]` is
the job given to worker `w`.

- `costs` is square: one row per worker and one column per job. A matrix that
  is not square stops the program.
- Costs may be negative.
- With no workers the cost is zero and no job is given.
- When several assignments cost the same, any one of them may be returned.
- Use dynamic programming over subsets of jobs: the first k workers take
  exactly some set of k jobs, and the cheapest way to do that depends only on
  the set. This takes O(2^n * n) time and O(2^n) space.
- The matrix passed in is left as it was.

---

Solution: [`assignment_by_subsets.mi`](assignment_by_subsets.mi) · Tests: [`assignment_by_subsets_test.mi`](assignment_by_subsets_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
