# Rope in Miri

A rope, also called a cord, is a way to hold a long text so
that joining two texts and cutting one apart are cheap. Its leaves hold pieces
of the text, read left to right; each internal node holds the length of its
left part, the count or weight that tells a reader how far into the text the
right part begins. Write it as a persistent value: a recursive enum `Rope` with
two variants, `Leaf(text)` holding a string, and `Node(count, left, right)`
holding the length of `left` and its two parts.

No operation changes a rope. Joining two ropes makes a new node that shares both,
and a split rebuilds only the path down to the cut.

Positions count characters, not bytes, so a character such as `ï` takes one
position.

Write these functions over `Rope`:

- `from_text(text)` returns a rope holding `text` as a single leaf.
- `length(rope)` returns the number of characters.
- `concatenate(first, second)` returns the text of `first` followed by the text
  of `second`, in constant time.
- `char_at(rope, index)` returns the character at a position counted from zero,
  as a one-character string, or `None` when the position is negative or not
  below the length. Use the counts on the way down to find the leaf in
  O(depth) time.
- `split(rope, position)` returns the characters before `position` and the
  characters from `position` on, as a pair of ropes, or `None` when `position`
  is negative or past the length. The split at the start or the end gives an
  empty piece. The rope itself is left as it was.
- `to_text(rope)` returns all the characters as one string.

---

Solution: [`finger_counted_rope.mi`](finger_counted_rope.mi) · Tests: [`finger_counted_rope_test.mi`](finger_counted_rope_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
