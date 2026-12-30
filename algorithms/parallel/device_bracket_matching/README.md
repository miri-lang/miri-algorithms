# GPU bracket matching in Miri

Matching brackets, also called checking balanced parentheses, is the standard
exercise for a stack: push each opening bracket, and pop one for each closing
bracket. A stack makes every step wait for the one before it. The same pairs come
out of a prefix sum and a sort, which a graphics processor runs with one thread
per byte. Write it in the Miri programming language, a statically typed, natively
compiled programming language with first-class GPU programming.

The task is one function on a fixed-size array of bytes, which runs on the
device:

- `device_bracket_matching(bytes)` takes an array of `Size` bytes, where `Size`
  is a value parameter. It returns the pairs of matching brackets, each as the
  position of the opening bracket and the position of the closing one, in
  ascending order of the opening bracket, or `None` when the brackets are not
  balanced.

The brackets are `()`, `[]` and `{}`; every other byte is ignored. The brackets
are not balanced when

- an opening bracket is never closed,
- a closing bracket has nothing to close, or
- a bracket is closed by one of another kind, as in `([)]`.

A text with no brackets is balanced and has no pairs, and so is a text of no
bytes.

Count each opening bracket as +1 and each closing bracket as -1. The prefix sums
give the nesting depth at every byte, and they show the first two faults: a sum
below zero, or a last sum that is not zero. A bracket and its partner have the
same depth, with no other bracket of that depth between them. A sort by depth
that keeps equal depths in their order, a stable sort, therefore puts every
opening bracket right before its partner. Comparing the two kinds shows the third
fault.

The cost is O(n log n log d) operations in total, where d is the deepest nesting,
in O(log n log d) launches of n threads each, and O(n) memory on the device.

---

Solution: [`device_bracket_matching.mi`](device_bracket_matching.mi) · Tests: [`device_bracket_matching_test.mi`](device_bracket_matching_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
