# Caesar cipher in Miri

Write the Caesar cipher, also called a shift cipher: each letter of a text is
replaced by the letter a fixed number of places further along the alphabet.

- `caesar_encrypt(text, shift)` moves every letter from A to Z and from a to z
  `shift` places forward, wrapping from Z back to A, and keeps its case.
- `caesar_decrypt(text, shift)` undoes `caesar_encrypt` with the same shift.

Every other character, a digit, a space, punctuation or a letter outside the
basic Latin alphabet such as `é`, `ж` or `字`, is kept as it is. The shift may
be any integer, including a negative one, which moves backward, and the
largest and smallest integers; a multiple of 26 changes nothing. An empty text
stays empty. Both functions take time proportional to the length of the text,
counted in characters.

---

Solution: [`caesar_cipher.mi`](caesar_cipher.mi) · Tests: [`caesar_cipher_test.mi`](caesar_cipher_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
