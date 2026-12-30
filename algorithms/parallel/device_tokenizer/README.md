# GPU tokenizer in Miri

A tokenizer, also called a lexer or scanner, is the first stage of a compiler: it
splits a text into words, numbers, strings, comments and symbols. It is usually a
loop that carries a state from byte to byte. This one has no such loop: every
byte is looked at by its own thread on a graphics processor, and the number of
tokens is not known until they have done so. Write it in the Miri programming
language, a statically typed, natively compiled programming language with
first-class GPU programming.

The task is two types and one function on a fixed-size array of bytes, which
runs on the device:

- `TokenKind` is one of `Word`, `Number`, `Quotation` (a string), `Remark` (a
  comment) and `Symbol`.
- `Token` holds `start`, the position of its first byte, and `kind`.
- `device_tokenizer(bytes)` takes an array of `Size` bytes, where `Size` is a
  value parameter, and returns a list of the tokens in the order they start.

The rules of the language are small:

- Spaces, tabs and line endings separate tokens and are none themselves.
- A run of ASCII letters, digits and underscores is one token: a number when it
  starts with a digit, and otherwise a word.
- A quote `"` opens a string, which runs to the next quote that has no backslash
  escaping it. A string that is never closed runs to the end of the text.
- A hash `#` outside a string opens a comment, which runs to the end of its line.
- Any other byte is a symbol of its own.

Nothing inside a string or a comment starts a token. A text of no bytes, or of
white space alone, has no tokens, and a text of only symbols has one at every
byte.

There are three stages. A scan that composes automaton transitions gives the
state at every byte: code, string, escape or comment. With the state known, a
byte starts a token or not depending only on itself and the byte before it. A
prefix sum over the starts numbers the tokens, each start moves to the place its
number gives, and one token is built from each. The last number is the number of
tokens.

The cost is O(n log n) operations in total, in O(log n) launches of at most n
threads each, and O(n) memory on the device.

---

Solution: [`device_tokenizer.mi`](device_tokenizer.mi) · Tests: [`device_tokenizer_test.mi`](device_tokenizer_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
