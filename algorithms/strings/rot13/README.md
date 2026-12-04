# ROT13 in Miri

Write ROT13, short for "rotate by 13 places": the Caesar cipher with a fixed
shift of thirteen, used to hide spoilers and punchlines in plain sight.

`rot13(text)` replaces every letter from A to Z and from a to z by the letter
thirteen places further along the alphabet, wrapping from Z back to A, and
keeps its case. Every other character, a digit, a space, punctuation or a
letter outside the basic Latin alphabet such as `è`, `и` or `語`, is kept as
it is. Thirteen is half the alphabet, so applying the function twice gives the
original text back. An empty text stays empty. The cost is proportional to the
length of the text, counted in characters.

---

Solution: [`rot13.mi`](rot13.mi) · Tests: [`rot13_test.mi`](rot13_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
