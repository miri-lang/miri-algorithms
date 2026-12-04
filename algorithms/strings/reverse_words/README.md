# Reverse words in Miri

Write `reverse_words(text)`, which returns the words of a text in the
opposite order, also called reversing the words of a sentence.

A word is a run of characters other than whitespace, and it is kept exactly as
written: its own characters are not reversed, and punctuation stays with the
word it touches, so `Hello, world!` becomes `world! Hello,`. Any whitespace
separates words, including tabs, line breaks and the whitespace of other
scripts, such as the ideographic space.

The result has the words separated by single spaces, whatever whitespace stood
between them, and has no whitespace before its first word or after its last.
A text without words, empty or made of whitespace only, gives the empty text.
The text may hold any characters.

The function runs in time linear in the length of the text.

---

Solution: [`reverse_words.mi`](reverse_words.mi) · Tests: [`reverse_words_test.mi`](reverse_words_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
