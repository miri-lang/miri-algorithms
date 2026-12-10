# Greedy coin change in Miri

The greedy way to make change, also called the cashier's algorithm: pay an
amount with as many of the largest coin as fit, then as many of the next
largest, and so on down. It is fast and, for the coins in everyday use,
always pays with the fewest coins. For some coin systems it does not: from 1,
3 and 4 it pays 6 as 4 + 1 + 1, where 3 + 3 is one coin fewer. A coin system
for which the greedy rule always pays with the fewest coins is called
canonical.

Write two functions.

`greedy_change(coins, amount)` returns the coins the greedy rule pays
`amount` with, largest first, or `None` when something is still left to pay
after the smallest coin has been used.

- Every denomination is positive; a denomination listed twice changes
  nothing, and the denominations come in no particular order.
- Zero is paid with no coins: an empty list. The amount must not be negative.
- Without the coin 1 the greedy rule can miss an amount that can be paid:
  from 3 and 5 it takes 5 for 9 and is left with 4, then 3, then 1, so the
  answer is `None` although 3 + 3 + 3 pays it.
- The running time is O(k log k + m) for k denominations and m coins paid.

`is_canonical(coins)` returns whether the greedy rule pays every amount with
as few coins as possible.

- The denominations must include 1, so that every amount can be paid; the
  program stops when they do not.
- 1, 5, 10 and 25 is canonical; 1, 3 and 4 is not.
- Decide it in O(k log k + k * b) time, with b the sum of the two largest
  coins: by a theorem of Kozen and Zaks, if the greedy rule is ever beaten it
  is beaten on an amount below b, so comparing it with the fewest coins on
  those amounts, found by dynamic programming, is enough.

The caller's list of denominations is left as it was.

---

Solution: [`coin_change_greedy.mi`](coin_change_greedy.mi) · Tests: [`coin_change_greedy_test.mi`](coin_change_greedy_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
