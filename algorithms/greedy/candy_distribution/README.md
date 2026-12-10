# Candy distribution in Miri

Children stand in a row, and each has a rating. Hand out candies so that
every child gets at least one, and a child with a higher rating than a
neighbour gets more candies than that neighbour. Children with equal ratings
need not get equal numbers. Use as few candies in total as possible.

Write `candies(ratings)`, which takes the ratings in row order and returns
how many candies each child gets, in the same order.

- The distribution returned has the smallest possible total; in it, every
  child gets the least it can get in any valid distribution.
- An empty row gets an empty list. Ratings may be zero or negative.
- The caller's list is left as it was.
- The running time is O(n).

For ratings `1 0 2` the answer is `2 1 2`, five candies.

---

Solution: [`candy_distribution.mi`](candy_distribution.mi) · Tests: [`candy_distribution_test.mi`](candy_distribution_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
