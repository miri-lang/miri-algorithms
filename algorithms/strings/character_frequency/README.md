# Character frequency in Miri

Write `character_frequency(text)`, which counts how many times each character
occurs in `text` and returns a map from character to count. For "banana" the
map is b: 1, a: 3, n: 2. This is also called a character histogram.

Characters are Unicode code points and are counted exactly: case, accents,
spaces and punctuation all count, and letters of other scripts, Chinese
characters and emoji are counted whole. An empty text gives an empty map. The
order of the map's entries carries no meaning.

The cost must be linear in the number of characters.

---

Solution: [`character_frequency.mi`](character_frequency.mi) · Tests: [`character_frequency_test.mi`](character_frequency_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
