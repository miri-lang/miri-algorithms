# Partition labels in Miri

Cut a text into consecutive parts so that every character occurs in at most
one part, and make as many parts as possible. For `"ababcbacadefegdehijhklij"`
the answer is `"ababcbaca"`, `"defegde"` and `"hijhklij"`: each letter stays
inside one part, and no further cut keeps that true.

Write `partition_labels(text)`, which returns the parts in order.

- Joined together, the parts give back the text; every part is non-empty.
- An empty text has no parts.
- Characters are compared whole, accented letters included.
- The running time is O(n), and the extra space beyond the returned parts is
  proportional to the number of distinct characters.

---

Solution: [`partition_labels.mi`](partition_labels.mi) · Tests: [`partition_labels_test.mi`](partition_labels_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
