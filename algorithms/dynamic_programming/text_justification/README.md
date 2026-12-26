# Text justification in Miri

Also called line breaking or word wrapping by least raggedness. Write
`text_justification(words, width)`, which breaks a list of words into lines of
at most `width` characters so that the lines are as even as possible, and
returns the breaks and the justified text of each line.

- The words keep their order and are set on consecutive lines, one space
  between the words of a line. A word is a text with no space in it, and
  `width` is at least 1.
- The slack of a line is the width left after its words and the single spaces
  between them. The cost of a line that is not the last is the square of its
  slack. The last line is set without padding and costs nothing. The cost of a
  setting is the sum of these costs; the least cost is the best.
- Return the least cost, the index of the first word of each line, and the text
  of each line. Every line but the last is exactly `width` characters long: its
  slack is shared out over the gaps between its words, the leftmost gaps taking
  the extra spaces first, and a line of one word is padded on the right. The
  last line is set with single spaces.
- Among settings of equal cost, the first line takes as many words as it can
  with that cost.
- No words give no lines and cost 0. A word longer than `width` is an error,
  returned as a `Result` that names the word; it is not a program fault.
- Time O(n * k) for n words, where k is the most words that fit on a line, and
  space O(n).

---

Solution: [`text_justification.mi`](text_justification.mi) · Tests: [`text_justification_test.mi`](text_justification_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
