# Coin change (fewest coins) in Miri

Write `fewest_coins(coins, amount)`, also called the minimum coin change
problem: return a smallest collection of coins that adds up to `amount`,
every denomination in `coins` used any number of times, or `None` when no
collection does. Return the coins themselves, largest first, not only their
number: 11 from 1, 2 and 5 is `[5, 5, 1]`.

- Every denomination is positive; a denomination listed twice changes
  nothing. The amount must not be negative.
- Zero is made with no coins: an empty list. With no denominations, only
  zero can be made.
- Taking the largest coin that fits is not always the fewest: 6 from 1, 3 and
  4 is `[3, 3]`, not `[4, 1, 1]`.
- Of several smallest collections, return the one whose coins are largest
  earliest: 10 from 4, 5 and 6 is `[6, 4]`, not `[5, 5]`.
- Use dynamic programming in O(k * amount) time for k denominations, keeping
  one row of counts and one row of chosen coins: O(amount) space.

---

Solution: [`coin_change_fewest_coins.mi`](coin_change_fewest_coins.mi) · Tests: [`coin_change_fewest_coins_test.mi`](coin_change_fewest_coins_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
