# Letter combinations of a phone number in Miri

Write `letter_combinations(digits)`, which returns every word a run of digits
can spell on a telephone keypad, taking one letter from each key in turn, and
`keypad_letters(digit)`, which returns the letters on one key.

- The keys carry 2 `abc`, 3 `def`, 4 `ghi`, 5 `jkl`, 6 `mno`, 7 `pqrs`,
  8 `tuv` and 9 `wxyz`. `0`, `1` and any character that is not a digit carry
  no letters.
- Return the words in alphabetical order: `"23"` spells `ad`, `ae`, `af`,
  `bd`, `be`, `bf`, `cd`, `ce`, `cf`.
- A repeated digit takes a letter for each press: `"22"` spells nine words.
- A character with no letters leaves nothing to spell, so the result is
  empty. The empty text spells one word, the empty one.
- Build the words by backtracking over the digits: O(n) work per word for n
  digits.

---

Solution: [`letter_combinations.mi`](letter_combinations.mi) · Tests: [`letter_combinations_test.mi`](letter_combinations_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
