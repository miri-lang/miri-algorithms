# Anagram check in Miri

Write `is_anagram(first, second)`, which returns whether `second` is a
rearrangement of `first`: the same characters, each occurring the same number
of times, in any order. "listen" and "silent" are anagrams.

Characters are compared exactly, as Unicode code points: case, accents, spaces
and punctuation all count, so "Listen" and "silent" are not anagrams, nor are
"été" and "ete". Two empty texts are anagrams of each other.

The cost must be linear in the total number of characters.

---

Solution: [`is_anagram.mi`](is_anagram.mi) · Tests: [`is_anagram_test.mi`](is_anagram_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
