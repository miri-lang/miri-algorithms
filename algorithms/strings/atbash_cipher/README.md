# Atbash cipher in Miri

Write the Atbash cipher, a substitution that reads the alphabet backwards:
A becomes Z, B becomes Y, and so on to Z, which becomes A.

`atbash(text)` replaces every letter from A to Z and from a to z by its
mirror in the alphabet and keeps its case. Every other character, a digit, a
space, punctuation or a letter outside the basic Latin alphabet such as `ü`,
`λ` or `中`, is kept as it is. Mirroring twice gives the letter back, so the
same function enciphers and deciphers. An empty text stays empty. The cost is
proportional to the length of the text, counted in characters.

---

Solution: [`atbash_cipher.mi`](atbash_cipher.mi) · Tests: [`atbash_cipher_test.mi`](atbash_cipher_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
