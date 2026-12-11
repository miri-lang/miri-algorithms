# Autocomplete in Miri

Also called type-ahead or ranked prefix completion. Write an index of words
with counts, and `top_completions(index, prefix, k)`, which returns the `k`
words that begin with `prefix`, ranked for a search box.

- `add(index, word, count)` returns the index with `count` added to the weight
  of `word`. A word added again has its counts summed. A count of zero or less
  adds nothing, so every word in the index has a positive weight. The index
  passed in is not changed.
- `weight_of(index, word)` returns the total weight of `word`, or `None` when
  the index does not hold it as a word. A prefix that is only the start of
  other words is not a word.
- `top_completions(index, prefix, k)` returns up to `k` words that begin with
  `prefix`, the heaviest first, and in alphabetical order among words of equal
  weight. The prefix itself counts as a completion when it is a word. The
  empty prefix ranks every word. The result is empty when no word begins with
  `prefix`, or when `k` is not positive.

Letters are compared as characters, so an accented letter is one letter of a
prefix.

---

Solution: [`autocomplete.mi`](autocomplete.mi) · Tests: [`autocomplete_test.mi`](autocomplete_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
