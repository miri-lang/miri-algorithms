# Z-algorithm string search in Miri

Also called Z-function search. Write `z_search(pattern, text)`, which returns
the positions at which `pattern` occurs in `text`, in ascending order, counted
in characters. Also write `z_array(text)`, which the search uses.

- `z_array(text)` returns, for each position `i` of the text, the length of the
  longest run of characters that starts at `i` and equals the start of the
  text. Entry 0 is the length of the text, and the empty text gives an empty
  list.
- Occurrences may overlap: "aa" occurs in "aaaa" at 0, 1 and 2.
- A pattern that does not occur gives an empty list, and so does a pattern
  longer than the text.
- The empty pattern occurs at every position from 0 up to and including the
  length of the text: "" in "abc" gives 0, 1, 2 and 3. The empty text holds
  only the empty pattern.
- Characters are whole: an accented letter, a CJK character or an emoji is one
  character, so positions are counted in characters, not bytes.

The search must work for any text, including text that contains characters
such as `|` or `#`; it must not rely on a character that the texts never
contain. The cost must be O(m + n) for a pattern of m characters and a text of
n characters.

---

Solution: [`z_algorithm.mi`](z_algorithm.mi) · Tests: [`z_algorithm_test.mi`](z_algorithm_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
