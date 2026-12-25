# UTF-8 decoding in Miri

Also called UTF-8 validation, since a decoder that accepts only well-formed
input is also the check that bytes are valid UTF-8. Write `utf8_decode(bytes)`,
which turns a list of bytes into text.

- The result is `Result.Ok` with the text, or `Result.Err` with a message.
- A character takes one to four bytes. Its lead byte says how many, and every
  byte after the lead must be a continuation byte, from 0x80 to 0xBF.
- Only well-formed sequences are accepted, as the Unicode standard defines
  them (Table 3-7). Each of these is refused:
  - a stray continuation byte, with no character before it;
  - the lead bytes C0 and C1, which only start overlong forms, and the lead
    bytes F5 to FF, which never begin a character;
  - an overlong form, which writes a code point in more bytes than it needs;
  - a surrogate, the code points U+D800 to U+DFFF;
  - a code point above U+10FFFF;
  - a sequence cut short by the end of the list;
  - a continuation byte that is missing, where another byte follows the lead.
- Every error names the 0-based byte offset of the fault, in the form
  `byte 2 is a continuation byte with no character before it`. Offsets count
  bytes. The first fault in the list is the one reported.
- The empty list decodes to the empty text. Text decoded from valid bytes is
  the characters they encode, in order.

Build the text with `String.from_code_point`. The argument is not changed.

The reference inputs are the published ones: the boundary sequences of the
Unicode standard's table of well-formed byte sequences, and the malformed
cases of Markus Kuhn's UTF-8 decoder stress test, written as byte lists.

The cost must be O(n) for n bytes.

---

Solution: [`utf8_decoding.mi`](utf8_decoding.mi) · Tests: [`utf8_decoding_test.mi`](utf8_decoding_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
