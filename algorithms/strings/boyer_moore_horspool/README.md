# Boyer–Moore–Horspool string search in Miri

Also called Horspool search. Write `boyer_moore_horspool(pattern, text)`,
which returns the positions at which `pattern` occurs in `text`, in ascending
order, counted in characters.

- Occurrences may overlap: "aa" occurs in "aaaa" at 0, 1 and 2.
- A pattern that does not occur gives an empty list, and so does a pattern
  longer than the text.
- The empty pattern occurs at every position from 0 up to and including the
  length of the text: "" in "abc" gives 0, 1, 2 and 3. The empty text holds
  only the empty pattern.
- Characters are whole: an accented letter, a CJK character or an emoji is one
  character, so positions are counted in characters, not bytes.

Compare the pattern with the text from its last character backwards. After a
mismatch, or after a full match, slide the pattern by the bad-character shift:
for the text character under the pattern's last position, the distance from its
last occurrence among the pattern's first m - 1 characters to the end of the
pattern, or m when it does not occur there.

Also write `bad_character_shifts(pattern)`, which returns that shift table as a
map from each character to its shift. Characters that do not occur among the
first m - 1 characters have no entry, and the empty and one-character patterns
give an empty map.

The cost must be O(m) to build the table and O(n * m) comparisons in the worst
case, for a text of n characters and a pattern of m characters.

---

Solution: [`boyer_moore_horspool.mi`](boyer_moore_horspool.mi) · Tests: [`boyer_moore_horspool_test.mi`](boyer_moore_horspool_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
