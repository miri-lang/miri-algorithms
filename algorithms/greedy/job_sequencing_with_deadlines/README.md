# Job sequencing with deadlines in Miri

Time is divided into slots 1, 2, 3, and so on, and one job runs per slot.
Each `Job` has a `name`, a `deadline` and a `profit`: it takes one slot, and
earns its profit only if it runs in a slot no later than its deadline.

Write `sequence_jobs(jobs)`, which returns a schedule with the largest total
profit: the chosen jobs in the order they run, such that running them back to
back from slot 1 every one of them meets its deadline.

- Use the greedy rule: take the jobs from the most profitable down, give each
  one the latest free slot no later than its deadline, and leave it out when
  there is none.
- A job whose deadline is below one can never run and is left out.
- When several schedules earn the most, any one of them may be returned.
- A negative profit stops the program.
- The caller's list is left as it was.
- The running time is O(n^2) for n jobs.

---

Solution: [`job_sequencing_with_deadlines.mi`](job_sequencing_with_deadlines.mi) · Tests: [`job_sequencing_with_deadlines_test.mi`](job_sequencing_with_deadlines_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
