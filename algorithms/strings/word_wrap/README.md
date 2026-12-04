# Word wrap in Miri

Write `word_wrap(text, width)`, which breaks a text into lines no wider than
`width` characters by greedy line filling, also called the greedy line
breaking or text wrapping algorithm.

A word is a run of characters other than whitespace. The words keep their
order; within a line they are separated by single spaces, whatever whitespace
stood between them in the text, line breaks included. Each line takes every
further word that still fits, and the first word that does not fit starts the
next line. The lines carry no leading or trailing spaces.

The width counts characters, not bytes and not display columns: `Grüße` is
five characters wide, and so is a word of five ideographs. The width must be
at least one. A word longer than the width is not broken: it stands alone on
its own line, which is then longer than the width. A text without words,
empty or whitespace only, has no lines.

The function runs in time linear in the length of the text.

---

Solution: [`word_wrap.mi`](word_wrap.mi) · Tests: [`word_wrap_test.mi`](word_wrap_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
