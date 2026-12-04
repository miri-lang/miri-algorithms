# Pangram check in Miri

Write `is_pangram(text, alphabet)`, which returns whether `text` uses every
letter of `alphabet` at least once. A sentence that does is a pangram, such as
"The quick brown fox jumps over the lazy dog". The alphabet defaults to the 26
letters of English; passing another one checks pangrams in other languages,
such as the 33 letters of Russian or English with the German umlauts and ß.

- Case is ignored, in the text and in the alphabet: "A" counts for "a", "Ё"
  for "ё".
- Characters outside the alphabet (digits, punctuation, spaces, letters of
  other alphabets) neither count nor hurt.
- An accented letter is a letter of its own: "é" does not stand in for "e".
- The empty text is not a pangram of a non-empty alphabet; every text is a
  pangram of the empty alphabet.

The cost must be linear in the lengths of the text and the alphabet.

---

Solution: [`is_pangram.mi`](is_pangram.mi) · Tests: [`is_pangram_test.mi`](is_pangram_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
