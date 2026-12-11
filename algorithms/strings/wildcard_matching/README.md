# Wildcard matching in Miri

Wildcard matching, also called glob matching, checks whether a whole text
matches a pattern. Write `wildcard_match(text, pattern)`, which returns whether
the whole of `text` matches `pattern`.

- In the pattern, `?` stands for any one character and `*` for any sequence of
  characters, the empty one included. Every other character matches itself.
- The whole text must match the whole pattern: "cat" matches `c?t` and `c*t`,
  but "cats" does not match `cat`.
- Consecutive stars match the same as one star, and `*` alone matches any text.
- An empty pattern matches only the empty text.
- Characters are whole: an accented letter, a CJK character or an emoji is one
  character, so `?` matches it as one.

The cost must be O(n · m) for a text of n characters and a pattern of m
characters, and the extra space must be linear in their lengths. The inputs
are left as they were.

---

Solution: [`wildcard_matching.mi`](wildcard_matching.mi) · Tests: [`wildcard_matching_test.mi`](wildcard_matching_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
