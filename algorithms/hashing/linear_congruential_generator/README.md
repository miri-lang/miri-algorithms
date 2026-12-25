# Linear congruential generator in Miri

A linear congruential generator, the simplest pseudorandom number source: each
state follows from the one before it as `state' = (multiplier * state +
increment) mod modulus`. Also called an LCG. It gives the same numbers for the
same seed, so a program that needs repeatable random numbers, such as a test,
can replay them.

Write the generator as a class with these operations:

- `LinearCongruentialGenerator(seed, multiplier, increment, modulus)` starts a
  generator at `seed`, which must be from 0 up to the modulus minus one.
- `next_value()` advances the state and returns it.
- `next_in_range(low, high)` returns an integer from `low` up to, not
  including, `high`, spread evenly over that range. The range must be
  non-empty and no wider than the modulus.

Also write:

- `numerical_recipes(seed)` returns a generator with the constants from
  Numerical Recipes: multiplier `1664525`, increment `1013904223` and modulus
  `2^32`. From seed 1 its first values are `1015568748`, `1586005467`,
  `2165703038`.
- `shuffled_order(items, seed)` returns the elements of a list in an order
  fixed by `seed`, using the Fisher–Yates shuffle, and leaves the input as it
  was.

A seed or range outside what the operations accept stops the program.

The full-period cases come from the Hull–Dobell theorem: with a modulus of 16,
a multiplier of 5 and an increment of 3, every state from 0 to 15 is visited
before the sequence repeats. With an increment of 2 the sequence repeats early.

---

Solution: [`linear_congruential_generator.mi`](linear_congruential_generator.mi) · Tests: [`linear_congruential_generator_test.mi`](linear_congruential_generator_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
