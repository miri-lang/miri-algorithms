# Change making with a limited till in Miri

A cashier gives change from a till that holds a fixed number of each coin. Given
the till and an amount in cents, find the fewest coins from the till that make
the amount exactly, and the till that is left afterwards. Write
`make_change(till, amount)` in the Miri programming language.

- `Coin` is a struct with a `value` in cents and a `count` of how many coins
  of that value the till holds.
- `make_change` returns `Result.Ok` with a `Change`: the `coins` given, each
  value listed once for every coin given, and the `remaining` till, the same
  coin types in the same order with the counts left.
- The coins given must not be more than the till holds of each type. Among
  several ways with the fewest coins, any one may be returned.
- `make_change` returns `Result.Err` when the amount is negative, when a coin is
  worth less than 1 cent, when the till holds a negative count, or when no
  combination of the till's coins makes the amount. Zero cents needs no coins.

The limit matters. With unlimited coins, 6 cents from 4, 3 and 1 is 3 + 3, two
coins. From a till with one 3, it is 4 + 1 + 1, three coins, so the largest
coin first is not always the answer, and the choice has to be made by dynamic
programming over the counts.

The cost is O(k * a * c) for k coin types, an amount a and at most c coins of
a type.

---

Solution: [`change_making.mi`](change_making.mi) · Tests: [`change_making_test.mi`](change_making_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
