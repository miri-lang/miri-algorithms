# Minimum jumps to reach the end in Miri

Each position of a list holds the length of the longest jump that can be made
from it: from position i a jump lands anywhere from i + 1 to i + `lengths[i]`.
Write `minimum_jumps(lengths)`, which returns the fewest jumps that lead from
the first position to the last, and the positions the path lands on. The
problem is also known as jump game II.

- Return a `Jumps` holding the `count` of jumps and the `path` of positions,
  from the first to the last, or `None` when the last position cannot be
  reached.
- A list of one position is crossed with no jump; an empty list has no last
  position, so the answer is `None`.
- A negative length moves nowhere, like zero; a very large length must not
  overflow.
- Of several shortest paths, return the one whose every jump leaves from the
  first position that can reach where it lands.
- The list passed in is left as it was.
- Run in O(n) time. The count alone needs only how far the jumps reach so
  far; naming the path needs, for every position, where the jump onto it left
  from: O(n) space.

---

Solution: [`minimum_jumps.mi`](minimum_jumps.mi) · Tests: [`minimum_jumps_test.mi`](minimum_jumps_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
