# Task scheduler with a cooldown in Miri

A single processor runs tasks, each named by a string and each taking one time
unit. A name may occur many times, and every occurrence must be run. Two runs
of the same task must have at least `cooldown` time units between them; in a
time unit where nothing may run, the processor idles. Different tasks may run
back to back.

Write `schedule_tasks(tasks, cooldown)`, which returns a shortest schedule: a
list with one element per time unit, holding the task run in that unit, or
`None` for an idle unit.

- Run the task with the most runs left whenever more than one task may run,
  and break a tie by taking the name that sorts first.
- No tasks give an empty schedule; a cooldown of zero never idles.
- A negative cooldown stops the program. The caller's list is left as it was.
- The running time is O(L · k), where L is the length of the schedule and k
  the number of distinct tasks.

For tasks `A A A B B B` and a cooldown of 2, the schedule is
`A B idle A B idle A B`, eight time units.

---

Solution: [`task_scheduler.mi`](task_scheduler.mi) · Tests: [`task_scheduler_test.mi`](task_scheduler_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
