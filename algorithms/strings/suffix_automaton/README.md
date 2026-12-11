# Suffix automaton in Miri

Also called DAWG, the directed acyclic word graph, of a text. Write three
functions over the suffix automaton of a text, which is built once from the
text and then answers questions about its substrings:

- `contains(automaton, pattern)` returns whether `pattern` is a substring of
  the text the automaton was built from. The empty pattern is a substring of
  every text.
- `distinct_substring_count(text)` returns how many different non-empty
  substrings the text has. Equal substrings count once, so `"aaaa"` has four.
  The empty text has none.
- `longest_common_substring(first, second)` returns the longest substring that
  both texts contain. Where several shared substrings have the greatest length,
  the one that ends earliest in `second` is returned. When the two texts share
  no character, the result is the empty text.

Lengths and positions count characters: an accented letter, a CJK character
or an emoji is one character. Build the automaton with `suffix_automaton(text)`
to answer `contains` for several patterns over the same text.

---

Solution: [`suffix_automaton.mi`](suffix_automaton.mi) · Tests: [`suffix_automaton_test.mi`](suffix_automaton_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
