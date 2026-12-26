# Day of the week in Miri

Given a date, find the day of the week it fell on. Use Zeller's congruence, a
formula that needs no table of years, and write `weekday(calendar, year, month,
day)` in the Miri programming language. It returns the weekday of a date in the
Gregorian calendar, or in the Julian calendar, which the `Calendar` argument
selects.

- `Weekday` is an enum of the seven days, from `Sunday` to `Saturday`.
- `Calendar` is an enum with two cases, `Gregorian` and `Julian`. A Gregorian
  leap year is divisible by 4, except a century year, which must also be
  divisible by 400. A Julian leap year is any year divisible by 4.
- `weekday` returns `Result.Ok` with the weekday of a date that exists, or
  `Result.Err` with a message naming the fault when the date does not exist:
  a year below 1, a month outside 1 to 12, or a day outside the month, which
  includes 29 February in a common year.

The first and last days of every month are valid, and 1 January 2000 was a
Saturday. Walking day by day from a known date must give the same weekday as
the formula, across the whole 400-year cycle of the Gregorian calendar.

The cost of one date is O(1).

---

Solution: [`day_of_week.mi`](day_of_week.mi) · Tests: [`day_of_week_test.mi`](day_of_week_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
