# Bank account in Miri

A bank account holds money in whole cents and changes by deposits,
withdrawals and transfers between two accounts. Each operation is a function
that returns the new account and leaves the old one as it was, so a refused
operation changes nothing. The task is to write these operations in the
Miri programming language, with a history of transactions for each account.

Write the following. Every amount is an `int` in cents.

- `open_account(id)` returns a new account with that id, no money and an empty
  history.
- `deposit(account, amount)` returns `Result.Ok` with the account after the
  deposit, or `Result.Err` when `amount` is not more than zero.
- `withdraw(account, amount)` returns `Result.Ok` with the account after the
  withdrawal, or `Result.Err` when `amount` is not more than zero or is more
  than the balance.
- `transfer(source, destination, amount)` returns `Result.Ok` with both
  accounts after the move, or `Result.Err` when the two accounts have the same
  id, when `amount` is not more than zero, or when `source` does not hold
  `amount`. A transfer of the whole balance is allowed.

Each account keeps its history in the order the transactions were made. A
transfer is recorded on both accounts, naming the other account's id. A
refusal names what was wrong and the account it concerns.

Money is conserved: after any sequence of transfers the balances still add up
to the same total, and no balance ever goes below zero. An operation never
changes the account it was given.

The cost of one operation is O(h) for an account with h history entries.

---

Solution: [`bank_account.mi`](bank_account.mi) · Tests: [`bank_account_test.mi`](bank_account_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
