# Activity selection

An `Activity` occupies the half-open time interval from `start` up to, but
not including, `finish`. Two activities are compatible when their intervals
do not overlap; one may start at the moment another finishes.

Write `select_activities(activities)`, which returns a largest possible set
of mutually compatible activities, in the order they take place.

- Use the greedy rule: repeatedly take the compatible activity that finishes
  first.
- The input is in no particular order, and the caller's list is left as it
  was.
- The running time is O(n log n).
