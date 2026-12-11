# Lyndon factorization in Miri

A Lyndon word is a non-empty text that comes before each of its proper
suffixes in dictionary order, such as "aab", "abb" or "b". Every text can be
split into Lyndon words whose order never increases from left to right, and
there is only one such split: the Lyndon factorization. "banana" splits into
"b", "an", "an" and "a". This is also called Duval's algorithm, after the
method that finds it.

Write two functions:

- `lyndon_factorization(text)` returns the factors of the text, in order. Their
  concatenation is the text, each factor is a Lyndon word, and no factor is
  smaller than the one after it. "abaab" gives "ab" and "aab"; "aaaa" gives
  four factors of "a". The empty text gives no factors.
- `is_lyndon_word(word)` returns whether the word is a Lyndon word. The empty
  word is not one; "a" is; "aab" is; "aba", "aa" and "abab" are not.

Characters are compared whole, in code point order, so "a" comes before "é".
"éa" gives "é" and then "a": "é" is larger than "a", so the factors do not
increase.

The cost must be linear in the length of the text for the factorization.

---

Solution: [`lyndon_factorization.mi`](lyndon_factorization.mi) · Tests: [`lyndon_factorization_test.mi`](lyndon_factorization_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
