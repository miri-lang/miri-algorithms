# Vigenère cipher in Miri

Write the Vigenère cipher, a polyalphabetic substitution: a Caesar cipher
whose shift changes from letter to letter, taken in turn from the letters of
a key word.

- `vigenere_encrypt(text, key)` moves the i-th letter of the text forward
  along the alphabet by the shift of the key's letter at position i modulo
  the key's length, A for 0 up to Z for 25, wrapping from Z back to A and
  keeping the letter's case. The key is read without regard to case.
- `vigenere_decrypt(text, key)` undoes `vigenere_encrypt` with the same key.

Only the letters A to Z and a to z are enciphered. Every other character, a
space, a digit, punctuation or a letter outside the basic Latin alphabet such
as `é`, `м` or `字`, is kept as it is and does not use up a letter of the
key. Both functions return a `Result`: an error, with a message saying why,
when the key is empty or holds anything but the letters A to Z and a to z. An
empty text gives an empty text. The cost is proportional to the lengths of
the text and the key, counted in characters.

---

Solution: [`vigenere_cipher.mi`](vigenere_cipher.mi) · Tests: [`vigenere_cipher_test.mi`](vigenere_cipher_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
