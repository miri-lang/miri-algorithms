# Reverse a string in Miri

Write `reverse_string(text)`, which returns the characters of `text` in
reverse order.

A character is one Unicode code point, not one byte: accented letters, letters
of other alphabets, Chinese characters and emoji must each stay whole. An empty
text reverses to an empty text. A letter written as a base letter followed by a
combining mark is two code points, and the mark ends up in front of its letter;
grouping such sequences is not required.

The cost must be linear in the number of characters.

---

Solution: [`reverse_string.mi`](reverse_string.mi) · Tests: [`reverse_string_test.mi`](reverse_string_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
