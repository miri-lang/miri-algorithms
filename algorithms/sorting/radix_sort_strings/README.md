# String radix sort in Miri

String radix sort, also called MSD radix sort or most significant digit radix
sort, sorts strings one character at a time, starting from the first. The
texts are split into buckets by their first character, and each bucket is
split again by its second character, and so on, until every bucket holds a
single text or texts that are equal.

Write `radix_sort_strings(texts)`, which returns the elements of a list of
strings in ascending order using this radix sort.

- Strings are ordered by code point: the character `A` comes before `a`, and
  `é` (code point 233) comes after `z` (code point 122). Code point order is
  not locale order, so accented letters do not sort next to their plain
  letters.
- A text sorts before every text that starts with it, so `"a"` comes before
  `"ab"`, and the empty string comes first.
- Characters outside ASCII sort by their code point like any other: an emoji
  comes after every letter of the basic Latin alphabet, and a Chinese character
  comes between the accented letters and the emoji.
- The caller's list is left as it was; the sorted texts come back in a new
  list.
- The running time is proportional to the total number of characters, with a
  constant number of bucket slots for each group the sort forms.
- An empty list and a single-element list are returned unchanged.

---

Solution: [`radix_sort_strings.mi`](radix_sort_strings.mi) · Tests: [`radix_sort_strings_test.mi`](radix_sort_strings_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
