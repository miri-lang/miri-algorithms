# Level-order traversal in Miri

Also called breadth-first traversal. A binary tree is either empty or a node
holding a key, a left subtree and a right subtree. Its levels are the nodes at
the same depth: the root is level 0, its children level 1, and so on.

`level_order(tree)` returns the keys grouped by level, one list per level from
the root down. Within a level, the keys come from left to right, and a missing
child leaves no gap: a node with only a right child still sits to the right
of its level's other nodes. An empty tree has no levels, so it gives an empty
list.

Use a queue of subtrees still to visit: a node's children join the back of the
queue as the node is read, so the queue yields one level after another.

The traversal takes O(n) time for a tree of n nodes, and O(w) space for the
queue, where w is the largest number of nodes on one level.

---

Solution: [`level_order_traversal.mi`](level_order_traversal.mi) · Tests: [`level_order_traversal_test.mi`](level_order_traversal_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
