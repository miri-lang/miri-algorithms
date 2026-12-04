# Coin change (number of ways) in Miri

Write `coin_change_ways(coins, amount)`, which counts the different
collections of coins that add up to `amount`, also called the coin change
combinations problem. Every denomination in `coins` may be used any number of
times, and the order of the coins does not matter: 2 + 2 + 1 and 1 + 2 + 2 are
the same collection.

- Every denomination is positive. A denomination listed twice is counted once,
  and the order of `coins` does not change the answer.
- There is exactly one way to make zero, with no coins. An amount that cannot
  be made has zero ways; with no denominations at all, only zero can be made.
- The amount must not be negative.
- The counts grow very fast. Return `None` when the number of ways does not
  fit in an int, instead of stopping the program: making 405 from the coins 1
  to 405 has 9147679068859117602 ways and fits, making 406 from 1 to 406 does
  not.
- Use dynamic programming in O(k * amount) time for k denominations, keeping
  one row of the table: O(amount) space.

---

Solution: [`coin_change_ways.mi`](coin_change_ways.mi) · Tests: [`coin_change_ways_test.mi`](coin_change_ways_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
