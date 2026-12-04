# Collatz steps in Miri

Write `collatz_steps(n)`, which counts the steps the 3n + 1 rule takes to
bring a positive number `n` down to 1. A step halves an even number and turns
an odd number m into 3m + 1; 1 itself takes no steps. The rule is the subject
of the Collatz conjecture, also called the 3n + 1 problem or the hailstone
sequence, which says every positive number reaches 1.

`n` must be positive. A path may climb far above its starting number, and an
integer overflow stops the program, so the function states the range it
answers: also provide the constant `FIRST_OVERFLOWING_START`, the smallest
starting number whose path climbs past the `int` range (it is 8528817511).
Every smaller `n` must be answered.

The cost is one step of arithmetic per step of the path, and constant extra
space.

---

Solution: [`collatz_steps.mi`](collatz_steps.mi) · Tests: [`collatz_steps_test.mi`](collatz_steps_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
