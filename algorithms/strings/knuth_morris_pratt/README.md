# Knuth–Morris–Pratt string search in Miri

Also called KMP search. Write `knuth_morris_pratt(pattern, text)`, which
returns the positions at which `pattern` occurs in `text`, in ascending order,
counted in characters.

- Occurrences may overlap: "aa" occurs in "aaaa" at 0, 1 and 2.
- A pattern that does not occur gives an empty list, and so does a pattern
  longer than the text.
- The empty pattern occurs at every position from 0 up to and including the
  length of the text: "" in "abc" gives 0, 1, 2 and 3. The empty text holds
  only the empty pattern.
- Characters are whole: an accented letter, a CJK character or an emoji is one
  character, so positions are counted in characters, not bytes.

Also write `prefix_function(pattern)`, which the search uses. For each position
`i` of the pattern it returns the length of the longest proper prefix of
`pattern[0..=i]` that is also a suffix of it. A single character has no proper
prefix, so the first entry is 0; the empty pattern gives an empty list.

The text position never moves back after a mismatch. The cost must be O(n + m)
for a text of n characters and a pattern of m characters.

---

Solution: [`knuth_morris_pratt.mi`](knuth_morris_pratt.mi) · Tests: [`knuth_morris_pratt_test.mi`](knuth_morris_pratt_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
