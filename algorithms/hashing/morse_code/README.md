# Morse code in Miri

Also called International Morse code, the telegraph alphabet of dots and
dashes. Write the two directions of the code: `morse_encode(text)` and
`morse_decode(code)`.

The table covers the capital letters A to Z, the digits 0 to 9 and common
punctuation: `. , ? ' ! / ( ) & : ; = + - _ " $ @`. Its codes are the
International Morse code, for example `S` is `...` and `0` is `-----`.

- Encoding folds letters to capitals, so `"sos"` and `"SOS"` give the same
  code. `morse_encode("SOS")` gives `"... --- ..."`.
- Within a word, the codes of the letters are separated by one space. Words
  are separated by `" / "`: `HELLO WORLD` gives
  `".... . .-.. .-.. --- / .-- --- .-. .-.. -.."`.
- Runs of spaces in the text count as one word break, and leading or trailing
  spaces are ignored. The empty text encodes to the empty text.
- Decoding reads the same format back and gives capitals, with words separated
  by one space. The empty code decodes to the empty text.
- A character with no code, when encoding, is an error that names it. A code
  with no character, when decoding, is an error that names it too. Both are
  `Result.Err` with a message.

Encoding and decoding round-trip: every letter, digit and punctuation mark
survives a trip through the code, and so does any text whose words are
separated by single spaces, in capitals.

The cost must be O(n) for n characters.

---

Solution: [`morse_code.mi`](morse_code.mi) · Tests: [`morse_code_test.mi`](morse_code_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
