# Rabin–Karp string search in Miri

Also called rolling-hash search. Write `rabin_karp(pattern, text)`, which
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

Give each window of the text a hash: the code points of its characters, each
weighted by a power of a fixed base. Moving the window one character along
must update the hash in constant time, from the hash of the previous window.
Hash arithmetic wraps at 64 bits, so a window whose hash equals the pattern's
is only a candidate: it is reported only when its characters equal the
pattern's, one by one.

The cost must be O(n + m) expected for a text of n characters and a pattern of
m characters.

---

Solution: [`rabin_karp.mi`](rabin_karp.mi) · Tests: [`rabin_karp_test.mi`](rabin_karp_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
