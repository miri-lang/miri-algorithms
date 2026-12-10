# Lemonade change in Miri

A lemonade stand sells each lemonade for 5 and opens with an empty till.
Customers stand in a queue and pay one at a time with a single bill of 5, 10
or 20. Every customer must be given exact change at once, out of the money
already taken from the customers before them.

Write `can_give_change(bills)`, which returns whether every customer can be
served, given the bills in the order the customers pay.

- An empty queue is served.
- A bill other than 5, 10 or 20 stops the program.
- The running time is O(n) and the extra space O(1).

---

Solution: [`lemonade_change.mi`](lemonade_change.mi) · Tests: [`lemonade_change_test.mi`](lemonade_change_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
