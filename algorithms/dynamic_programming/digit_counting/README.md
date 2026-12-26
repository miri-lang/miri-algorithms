# Digit counting in Miri

Digit dynamic programming counts the whole numbers up to a limit whose digits
have a property, without looking at each number. The problem is also called
digit DP. Write two functions, both counting the numbers from 0 up to `limit`,
both limits included:

- `count_with_digit_sum(limit, target)`: how many numbers have digits that add
  up to `target`. For example, up to 100 there are nine numbers whose digits
  add up to 10: 19, 28, 37, 46, 55, 64, 73, 82 and 91.
- `count_without_repeated_neighbours(limit)`: how many numbers have no two
  equal digits next to each other. Up to 30 there are 29 such numbers; 11 and
  22 are not among them. The leading zeros of a shorter number are not digits,
  so 1 is good and 101 is good, while 100 is not.

Both limits must not be negative; a negative limit stops the program, and so
does a negative `target`. Zero is counted: it has digit sum zero and no
neighbours to repeat.

- Use dynamic programming over the digits of the limit, read from the most
  significant: a number below the limit agrees with it up to some place, is
  smaller there, and is free after that. For d digits and digit sums up to s,
  the digit-sum count takes O(d * s * 10) time and a table of O(d * s) entries;
  the neighbour count takes O(d * 10 * 10) time and a table of O(d * 10)
  entries.
- Each count is exact and must fit in an `int`; the limit may be as large as
  the largest `int`.
- The numbers are not enumerated, so a limit with many digits is no slower
  than a short one.

---

Solution: [`digit_counting.mi`](digit_counting.mi) · Tests: [`digit_counting_test.mi`](digit_counting_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
