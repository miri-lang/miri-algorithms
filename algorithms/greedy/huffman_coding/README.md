# Huffman coding in Miri

A prefix code gives every symbol a code of bits such that no code is the
beginning of another, so a text written with it can be read back without
separators. Huffman's algorithm finds a prefix code that makes a text as short
as possible, given how often each symbol occurs in it.

Write the code as a binary tree, `enum Tree`, with a `Leaf(symbol, count)`
for each symbol and a `Node(left, right, count)` joining two subtrees; a
symbol's code spells the path from the root to its leaf, `0` for each step
left and `1` for each step right. Then write:

- `weight(tree)`: the total count of the symbols under `tree`.
- `huffman_tree(counts)`: the tree for a map from symbol to count, or `None`
  when the map is empty. Build it with the greedy rule: start with one leaf
  per symbol and repeatedly join the two lightest trees under a new node,
  taking them from a min-heap, until one tree is left. Symbols of equal count
  may be joined in any order. A count below one stops the program.
- `huffman_codes(tree)`: a map from each symbol to its code. A tree of a
  single leaf gives its symbol the code `0`.
- `encode(text, codes)`: the codes of the characters of `text` in turn, or
  `None` when a character has no code. The empty text encodes to `""`.
- `decode(bits, tree)`: the text that `bits` spells, or `None` when it holds
  a character other than `0` and `1`, or stops partway through a code.

Building the tree takes O(n log n) for n symbols; encoding and decoding are
linear in the length of what they read. The caller's map is left as it was.

---

Solution: [`huffman_coding.mi`](huffman_coding.mi) · Tests: [`huffman_coding_test.mi`](huffman_coding_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
