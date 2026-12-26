# Dice sum probabilities in Miri

The distribution of the total of several dice. Write
`dice_sum_probabilities(count, faces)`, which rolls `count` fair dice, each
with the faces 1 to `faces` equally likely, and returns a list of floats whose
entry `t` is the probability that the total of the dice is `t`. The list runs
from `0` to `count * faces`, so it has `count * faces + 1` entries; totals too
small to reach hold zero.

Also write `probability_of_sum_at_least(distribution, total)`, which takes such
a list and returns the probability that the total is `total` or more.

- With no dice the total is zero with certainty. A single face always shows
  its one value.
- The probabilities of a distribution add up to 1, up to rounding.
- A threshold at or below zero is always reached, so its probability is 1.0.
- A negative number of dice, or a die with no faces, stops the program.
- Use dynamic programming over the dice, one die at a time, in
  O(count^2 * faces^2) time.

---

Solution: [`dice_sum_probabilities.mi`](dice_sum_probabilities.mi) · Tests: [`dice_sum_probabilities_test.mi`](dice_sum_probabilities_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
