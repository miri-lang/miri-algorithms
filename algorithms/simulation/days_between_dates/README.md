# Days between two dates in Miri

Count the days from one Gregorian date to another. The count is the difference
of the two dates' day numbers, where a day number is the count of days from 1
January of year 1, which is day 1. Write the program in the Miri programming
language.

- `Date` is a struct with `year`, `month` and `day`.
- `day_number(date)` returns `Result.Ok` with the day number of a date that
  exists, or `Result.Err` when it does not.
- `days_between(first, second)` returns `Result.Ok` with the number of days from
  `first` to `second`: zero for the same date, positive when `second` is later,
  and negative when it is earlier. It returns `Result.Err` when either date does
  not exist.

A date does not exist when its year is below 1, its month is outside 1 to 12,
or its day is outside its month. A leap year is divisible by 4, except a
century year, which must also be divisible by 400: 1900 is not a leap year and
2000 is. An error names the date at fault and what is wrong with it.

Examples: from 1 January 1970 to 1 January 2000 there are 10957 days, and from
28 February 2024 to 1 March 2024 there are 2.

The cost of one date is O(1).

---

Solution: [`days_between_dates.mi`](days_between_dates.mi) · Tests: [`days_between_dates_test.mi`](days_between_dates_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
