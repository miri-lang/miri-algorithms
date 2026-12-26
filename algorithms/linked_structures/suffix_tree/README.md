# Suffix tree in Miri

Also called a compact suffix trie. Write `SuffixTree`, which
indexes a text so that questions about its substrings are answered without
scanning the text again. `SuffixTree(text)` builds the index from a `String`
in one pass, online, with Ukkonen's algorithm: the text is read one character
at a time, and every suffix that is not yet in the tree is added as it is read.

- `contains(pattern)` returns whether `pattern` occurs in the text. The empty
  pattern occurs.
- `occurrences(pattern)` returns how many times `pattern` occurs, overlapping
  occurrences included: `"aaaa"` contains `"aa"` three times. The empty
  pattern occurs at each of the n + 1 positions from 0 to n, so it counts
  n + 1.
- `longest_repeated_substring()` returns the longest substring that occurs at
  least twice in the text, overlapping occurrences included, or `None` when no
  character occurs twice. When several substrings tie for longest, any one of
  them may be returned.
- `distinct_substrings()` returns how many different non-empty substrings the
  text has.

Positions and lengths count characters, not bytes: a text with `é` or other
non-ASCII characters is indexed by its characters. The text is not changed by
any query, and the tree is built once, when it is made.

The index is built in O(n) time and O(n) space for a text of n characters. A
query for a pattern of m characters takes O(m), and counting its occurrences
takes O(m + occurrences) more. The longest repeat and the distinct count take
time linear in the size of the tree.

---

Solution: [`suffix_tree.mi`](suffix_tree.mi) · Tests: [`suffix_tree_test.mi`](suffix_tree_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
