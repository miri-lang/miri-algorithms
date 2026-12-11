# Naive string search in Miri

Also called brute-force string search. Write `naive_search(pattern, text)`,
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

Try each starting position in turn and compare the characters. The cost must
be O(n * m) comparisons in the worst case, for a text of n characters and a
pattern of m characters; the other string searches in this group are measured
against it.

---

Solution: [`naive_search.mi`](naive_search.mi) · Tests: [`naive_search_test.mi`](naive_search_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
