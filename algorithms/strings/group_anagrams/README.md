# Group anagrams in Miri

Write `group_anagrams(words)`, which gathers a list of words into groups of
anagrams: words made of exactly the same characters, each the same number of
times. For "eat", "tea", "tan", "ate", "nat", "bat" the groups are
["eat", "tea", "ate"], ["tan", "nat"] and ["bat"].

The result is a list of groups. Groups appear in the order in which their
first word appears in the input, and the words of a group keep their input
order; a word given twice is listed twice. Characters are compared exactly, as
Unicode code points, so case and accents keep words apart. The empty word is
an anagram only of itself. No words give no groups. The list passed in is left
as it was.

For n words of at most k characters the cost must be O(n k log k).

---

Solution: [`group_anagrams.mi`](group_anagrams.mi) · Tests: [`group_anagrams_test.mi`](group_anagrams_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
