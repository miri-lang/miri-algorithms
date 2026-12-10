# Interval partitioning in Miri

Also called interval scheduling into rooms, or interval colouring. Each
`Lecture` occupies the half-open span of time from `start` up to, but not
including, `finish`; a lecture may start in a room at the moment another one
finishes there. Two lectures that overlap cannot share a room.

Write `assign_rooms(lectures)`, which returns the room of every lecture, in
the order the lectures are given, using as few rooms as possible.

- Rooms are numbered from 0 up, with no number skipped.
- Use the greedy rule: take the lectures in order of start time and put each
  one in the room that became free earliest, if it is free by then, or in a
  new room otherwise. Keep the rooms in a min-heap ordered by the time they
  become free.
- No lectures give an empty list.
- A lecture that does not finish after it starts stops the program.
- The caller's list is left as it was.
- The running time is O(n log n).

---

Solution: [`interval_partitioning.mi`](interval_partitioning.mi) · Tests: [`interval_partitioning_test.mi`](interval_partitioning_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
