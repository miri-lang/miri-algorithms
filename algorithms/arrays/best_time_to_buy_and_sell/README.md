# Best time to buy and sell stock in Miri

Write `best_time_to_buy_and_sell(prices)`. The list gives the price of a stock
on each day, in order. Buy once and sell once, on a later day, and return the
largest profit that trade can make. When no trade makes a profit, because the
prices never rise or there are fewer than two days, return zero. This is the
single-transaction version of the problem, also called the maximum
difference problem.

The solution makes one pass, in O(n) time and O(1) extra space, and leaves
the list passed in as it was.

---

Solution: [`best_time_to_buy_and_sell.mi`](best_time_to_buy_and_sell.mi) · Tests: [`best_time_to_buy_and_sell_test.mi`](best_time_to_buy_and_sell_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
