# Weighted job scheduling in Miri

Also called weighted interval scheduling. Write
`weighted_job_scheduling(jobs)`, which chooses jobs that do not overlap so that
the sum of their weights is as large as possible.

- A job has a `start`, a `finish` and a `weight`, all integers. It occupies the
  time from its start up to its finish. Two jobs are compatible when one
  finishes no later than the other starts, so jobs that touch at a moment can
  both be done, and a job of zero length is compatible with a job that ends
  where it starts.
- Return the total weight and the chosen jobs, in order of finish. Any one set
  of jobs reaching the largest total may be returned.
- A job of weight zero is never chosen, since leaving it out gives the same
  total.
- A job that finishes before it starts, or a negative weight, stops the program.
- No jobs give an empty schedule of weight 0. The list passed in is not changed.
- Time O(n log n) for n jobs, and space O(n).

---

Solution: [`weighted_job_scheduling.mi`](weighted_job_scheduling.mi) · Tests: [`weighted_job_scheduling_test.mi`](weighted_job_scheduling_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
