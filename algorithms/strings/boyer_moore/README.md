# Boyer–Moore string search in Miri

Write `boyer_moore(pattern, text)`, which returns the positions at which
`pattern` occurs in `text`, in ascending order, counted in characters. This is
the full Boyer–Moore search with both its bad-character rule and its
good-suffix rule, in the textbook form.

- Occurrences may overlap: "aa" occurs in "aaaa" at 0, 1 and 2.
- A pattern that does not occur gives an empty list, and so does a pattern
  longer than the text.
- The empty pattern occurs at every position from 0 up to and including the
  length of the text: "" in "abc" gives 0, 1, 2 and 3. The empty text holds
  only the empty pattern.
- Characters are whole: an accented letter, a CJK character or an emoji is one
  character, so positions are counted in characters, not bytes.

The search compares the pattern with the text from its last character
backwards. After a mismatch the window slides by the larger of two safe
shifts:

- the bad-character shift, which lines the mismatched text character up with
  its last occurrence in the pattern, if there is one to the left;
- the good-suffix shift, which lines the part of the pattern already matched up
  with another copy of itself preceded by a different character, or with a
  prefix of the pattern.

After a full match the window slides by the good-suffix shift of the whole
pattern, which is the pattern's smallest period.

Also write the two tables the search uses. `last_occurrences(pattern)` maps each
character to the index of its last occurrence in the pattern. `good_suffix_shifts(pattern)`
gives, for each position `j`, the shift when the character at `j` mismatches
and the characters after it have matched; entry 0 is the shift after a full
match. The empty pattern gives an empty map and an empty list.

The cost must be O(m) to build the tables and O(n * m) comparisons in the
worst case, for a text of n characters and a pattern of m characters.

---

Solution: [`boyer_moore.mi`](boyer_moore.mi) · Tests: [`boyer_moore_test.mi`](boyer_moore_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
