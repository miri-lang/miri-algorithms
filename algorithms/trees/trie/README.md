# Trie in Miri

A trie, also called a prefix tree, stores a set of
words by their letters: each node stands for a prefix, and has a child for each
letter that can follow it. Words that share a prefix share the nodes of that
prefix. Write it as a persistent value: a struct `Trie` with a flag `is_word`,
saying whether the prefix ending at the node is a word, and a map `children`
from each letter to the node that continues the word with it.

Letters are one-character strings. No operation changes a trie: `insert` returns
a new trie that shares every node it does not touch with the trie it was given.

Write these functions over `Trie`:

- `empty_trie()` returns a trie holding no words.
- `insert(trie, word)` returns the trie with `word` added. Inserting a word that
  is already held changes nothing. The empty word is a word like any other.
- `contains(trie, word)` returns whether `word` is held as a word. A prefix of a
  word is not a word unless it was inserted as one.
- `starts_with(trie, prefix)` returns whether some held word begins with
  `prefix`. The empty prefix is begun by every word, so it holds exactly when the
  trie holds a word.
- `count(trie)` returns the number of distinct words held.
- `words_with_prefix(trie, prefix)` returns, in alphabetical order, every held
  word that begins with `prefix`, the prefix itself included when it is a word.
  The result is empty when no word begins with it.

Each lookup takes time proportional to the length of the word or prefix, plus
the cost of the map lookups along the way; listing the words under a prefix
takes time proportional to the part of the trie below it.

---

Solution: [`trie.mi`](trie.mi) · Tests: [`trie_test.mi`](trie_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
