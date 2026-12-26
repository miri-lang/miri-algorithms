# Tokenizer in Miri

A tokenizer, also called a lexer or lexical analyser, splits source text into
the tokens a parser reads: numbers, names and operators. This one is for
arithmetic, written in the Miri programming language, a statically typed,
natively compiled programming language with first-class GPU programming.

Write the tokenizer for these token kinds: a whole number (`Number`, holding an
int), an identifier (`Identifier`, holding its name), and the operators and
brackets `Plus` for `+`, `Minus` for `-`, `Star` for `*`, `Slash` for `/`,
`Caret` for `^`, `LeftParen` for `(` and `RightParen` for `)`.

- `tokenize(source)` returns the tokens of the text, in order, each with the
  position of its first character. Positions count characters from 0.
- A run of digits is one number. Numbers are whole, so there is no decimal
  point, and a number too large for an int is an error.
- An identifier starts with a letter or an underscore and continues with
  letters, digits and underscores, so `rate_2` is one identifier.
- Whitespace separates tokens and is otherwise skipped. An empty source, or one
  with only whitespace, has no tokens.
- A character that starts no token is an error that names it and its
  position, as in `unexpected character '$' at position 6`.
- `to_text(tokens)` writes the tokens back as text, one space between tokens,
  so tokenizing its result gives the same tokens.

The source is not changed. The work takes time proportional to its length, and
the tokens are the memory it keeps.

---

Solution: [`tokenizer.mi`](tokenizer.mi) · Tests: [`tokenizer_test.mi`](tokenizer_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
