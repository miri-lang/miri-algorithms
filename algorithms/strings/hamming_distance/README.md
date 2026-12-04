# Hamming distance in Miri

Write the Hamming distance between two texts of the same length: the number
of positions at which their characters differ, which is the fewest
substitutions that turn one text into the other.

`hamming_distance(first, second)` returns that number. Lengths and positions
count characters, not bytes: `"café"` and `"cafe"` are both four characters
long and differ in one place. Characters are compared exactly, so letters of
different case differ, and two empty texts are at distance zero. Texts of
different lengths have no Hamming distance: the function returns a `Result`,
an error giving both lengths when they differ. The cost is proportional to
the length of the texts.

---

Solution: [`hamming_distance.mi`](hamming_distance.mi) · Tests: [`hamming_distance_test.mi`](hamming_distance_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
