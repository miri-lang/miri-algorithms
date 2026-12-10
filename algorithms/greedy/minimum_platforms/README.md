# Minimum number of platforms in Miri

Trains stop at a station. Each `Train` arrives at minute `arrival` and
departs at minute `departure`, and holds a platform for the whole of its stay,
both minutes included: a train that arrives at the minute another departs
cannot use that train's platform. No train may wait for a platform.

Write `minimum_platforms(trains)`, which returns the fewest platforms the
station needs so that every train can stop.

- Sort the arrivals and the departures, and sweep them together in time
  order, taking a freed platform before opening a new one.
- No trains need no platforms.
- A train that departs before it arrives stops the program.
- The caller's list is left as it was.
- The running time is O(n log n).

---

Solution: [`minimum_platforms.mi`](minimum_platforms.mi) · Tests: [`minimum_platforms_test.mi`](minimum_platforms_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
