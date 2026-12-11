# String period in Miri

Write three functions about the periods of a text. A period `p` of a text is a
length such that each character equals the character `p` places after it:
"abcabcab" has period 3, because it reads as "abc" repeated, cut short at the
end.

- `smallest_period(text)` returns the least period of the text. Every text has
  one, at most its length; the empty text has period 0. "abcabcab" gives 3 and
  "aabaa" gives 3.
- `all_periods(text)` returns every period in ascending order, the length of
  the text last. "abcabcab" gives `[3, 6, 8]`, and the empty text gives no
  periods.
- `repeated_block(text)` returns the shortest block that the text is made of
  two or more whole copies of, or nothing when it is not such a repetition.
  "abab" gives "ab"; "aaaa" gives "a"; "abcab" and the empty text give nothing.

Characters are whole: an accented letter, a CJK character or an emoji is one
character, so "日本日本" gives "日本" as its block.

The cost must be linear in the length of the text.

---

Solution: [`string_period.mi`](string_period.mi) · Tests: [`string_period_test.mi`](string_period_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
