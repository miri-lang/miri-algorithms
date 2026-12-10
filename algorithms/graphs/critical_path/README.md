# Critical path in Miri

The critical path method (CPM) finds how soon a project can finish when its
tasks depend on one another. The critical path is the longest chain of
dependent tasks: its total duration is the earliest finish of the whole
project, and delaying any task on it delays the project. It is the longest
path in the task graph, found in linear time.

Each task has a duration and a list of prerequisites, the tasks that must
finish before it can start. A task with no prerequisites may start at once.
Tasks may run in parallel whenever their prerequisites allow.

Define a `Task` struct with two fields: `duration`, a whole number of time
units that is not negative, and `prerequisites`, a list of the task numbers
(counted from zero) it waits for. Define a `Schedule` struct with two fields:
`finish_time`, the earliest time at which every task can have finished, and
`path`, one critical path as a list of task numbers in the order they run.
Write `critical_path(tasks)`, which takes the list of tasks, numbered by their
position in it.

The function returns `Result.Ok` with the `Schedule`. An empty list of tasks
finishes at `0` with an empty path. A single task is its own critical path.
Where several tasks or chains tie, any one may be reported as the critical
path, but the path's durations always add up to the finish time. When the
prerequisites form a cycle, no schedule exists: the function returns
`Result.Err` holding, in increasing order, the tasks that could not be placed,
which are those on a cycle and those that wait on one. A task that lists
itself as a prerequisite is a cycle. A negative duration, or a prerequisite
that is not a task number, stops the program.

The algorithm runs in O(V + E) time for V tasks and E prerequisite links.

---

Solution: [`critical_path.mi`](critical_path.mi) · Tests: [`critical_path_test.mi`](critical_path_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
