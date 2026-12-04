# Run-length encoding in Miri

Write run-length encoding, also called RLE, in both directions. A run is a
stretch of one character repeated; the encoding writes each run as its
length in decimal followed by the character, and leaves the length out when
it is one: `"WWWWBWW"` becomes `"4WB2W"`.

- `run_length_encode(text)` returns the encoding of `text`. A text holding a
  decimal digit is refused with an error, because a digit in the text could
  not be told apart from a count.
- `run_length_decode(encoded)` returns the text an encoding stands for. A
  count of one written out (`"1a"`) is accepted. A count that starts with 0,
  one too large for an `int`, or one at the end with no character after it
  is refused with an error that names its position.

Both return a `Result`. A run can be of any character, a space, a letter of
any alphabet or an emoji, and letters of different case are different runs.
Positions and lengths count characters, not bytes. An empty text encodes to
an empty text and back. Encoding takes time proportional to the length of the
text, decoding to the length of the encoding and of the text it gives.

---

Solution: [`run_length_encoding.mi`](run_length_encoding.mi) · Tests: [`run_length_encoding_test.mi`](run_length_encoding_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
