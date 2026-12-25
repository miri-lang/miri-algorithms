# Hex encoding in Miri

Also called base16. Write the conversion between bytes and hexadecimal text.

- `hex_encode(bytes)` returns the text of a list of bytes. Each byte becomes
  exactly two lowercase hexadecimal digits, the high digit first, with no
  separators: `[0, 255, 171, 16]` gives `"00ffab10"`. The empty list gives the
  empty text.
- `hex_decode(text)` reads text back into bytes, two digits per byte. Digits
  may be uppercase, lowercase or mixed. The result is `Result.Ok` with the
  bytes, or `Result.Err` with a message naming a 0-based position:
  - a character that is not a hex digit (0-9, a-f, A-F) is refused at its
    position;
  - a text with an odd number of digits is refused at its last character,
    which has no partner digit.
  - if both faults occur, the one that comes first in the text is reported.

Positions count characters, not bytes. The empty text decodes to the empty
list.

Every byte value from 0 to 255 must survive a round trip, and so must any
list of bytes: decoding the encoding gives back the list. Neither function
changes its argument.

The cost must be O(n) for n bytes.

---

Solution: [`hex_encoding.mi`](hex_encoding.mi) · Tests: [`hex_encoding_test.mi`](hex_encoding_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
