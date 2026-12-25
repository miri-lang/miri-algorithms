# LZ77 compression in Miri

Also called LZ77 sliding-window compression, the scheme behind the DEFLATE
family of formats. Write the compressor and its inverse over any list of
symbols: characters of a text, bytes, or numbers.

- `lz77_compress(items, window_size, look_ahead_size)` returns a list of
  tokens. Scanning from the left, it looks back through the last
  `window_size` symbols for the longest run that matches the input from the
  current position, copying at most `look_ahead_size` symbols. Each token is
  `(offset, length, next)`: the run starts `offset` symbols back and is
  `length` symbols long, and `next` is the symbol that follows the run.
- The run never includes the final symbol of the input, so every token has a
  `next` symbol. Where nothing matches, the token has offset 0 and length 0
  and is a literal. The empty input has no tokens.
- Among runs of equal length, the nearest one is taken.
- `lz77_expand(tokens)` rebuilds the symbols. A run may overlap the output it
  is writing: offset 1 and length 5 repeats the last symbol five times, so
  the copy goes one symbol at a time.
- Expansion returns `Result.Ok` with the symbols, or `Result.Err` with a
  message naming the first token it cannot expand: a negative length, an
  offset of 0 with a length, or an offset that reaches back past the symbols
  written so far.
- Both sizes are at least 0. A window of 0 or a look-ahead of 0 allows no
  references, so every token is a literal.

Worked example: `aabcaabc` with a window and look-ahead of 8 gives the tokens
`(0, 0, a)`, `(1, 1, b)`, `(0, 0, c)` and `(4, 3, c)`. The last token copies
`aab` from four symbols back, then writes `c`.

Expanding the tokens of any input gives the input back. Repetitive input
gives fewer tokens than symbols. The compressor leaves its argument as it
was.

The cost must be O(n * window_size * look_ahead_size) to compress n symbols,
by direct search, and O(n) to expand.

---

Solution: [`lz77.mi`](lz77.mi) · Tests: [`lz77_test.mi`](lz77_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
