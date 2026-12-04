# Word count in Miri

Write `word_counts(text)`, which returns a map from each word of a text to
the number of times it occurs, also called word frequency counting.

A word is a run of characters other than whitespace. Any whitespace separates
words: spaces, tabs, line breaks and the whitespace of other scripts, such as
the ideographic space. Punctuation at the two ends of a run is removed: the
common marks of Latin, Cyrillic and East Asian text, such as `.,;:!?"'()[]`,
`«»“”…—` and `。、「」`. Punctuation inside a word stays, so `don't` and
`well-known` are one word each, and a run made only of punctuation is no word
at all.

Words are counted in lower case, so `Word`, `word` and `WORD` are the same
word. Lower case is taken character by character, without folding one
spelling into another: `Straße` and `STRASSE` are different words. The text
may hold any characters. An empty text, or one of whitespace only, has no
words.

The function runs in time linear in the length of the text, with one map
update per word.

---

Solution: [`word_count.mi`](word_count.mi) · Tests: [`word_count_test.mi`](word_count_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
