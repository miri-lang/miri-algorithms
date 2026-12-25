# LZW compression in Miri

Also called Lempel-Ziv-Welch, after its three authors. Write the compressor and decompressor over bytes, with codes as
integers.

- The input is a list of bytes, so text is compressed through its bytes.
  Non-ASCII text is compressed as its bytes too, and decodes back to the same
  bytes.
- The dictionary starts with the 256 single bytes, coded 0 to 255. Each new
  sequence the input shows is given the next code, from 256 upward.
- `lzw_compress(bytes)` returns the list of codes. It holds the longest
  sequence already in the dictionary and extends it by one byte at a time;
  when the extension is new, it emits the code of the sequence held, learns
  the extension, and starts again from the byte just read. The empty input
  gives no codes.
- `lzw_decompress(codes)` rebuilds the same dictionary from the codes alone
  and returns `Result.Ok` with the bytes. A code can be one the decoder has
  not learned yet, when the input repeats a sequence as soon as it is learned.
  That code stands for the previous sequence followed by its own first byte.
- A code that is negative, or not in the dictionary at its position, is
  `Result.Err` with a message naming the code and its position.

The dictionary is not bounded, so codes are unbounded integers rather than a
fixed number of bits.

The classic example is `TOBEORNOTTOBEORTOBEORNOT`, which compresses to the
codes `84 79 66 69 79 82 78 79 84 256 258 260 265 259 261 263`. Input of
`aaaaaa` shows the case of a code that is learned and read in one step: it
compresses to `97 256 257`.

Compression then decompression gives back the input for any list of bytes.
Repetitive input gives fewer codes than bytes. Neither function changes its
argument.

The cost must be O(n) for n bytes.

---

Solution: [`lzw.mi`](lzw.mi) · Tests: [`lzw_test.mi`](lzw_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
