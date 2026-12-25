# Consistent hashing in Miri

Consistent hashing, also called a hash ring, assigns keys to nodes, such as
servers in a cache, so that adding or removing a node moves only the keys on
the part of the ring it takes over. Each node is placed on the ring at several
virtual points, so that its share of the keys is close to an equal share.

Write a `Ring` value holding the nodes, with these operations:

- `empty_ring(replicas)` returns an empty ring, where each node takes
  `replicas` points. `replicas` must be at least 1.
- `with_node(ring, node)` returns the ring with `node` added. A node already on
  the ring is not added twice, and the ring comes back unchanged.
- `without_node(ring, node)` returns the ring with every point of `node`
  removed. A node not on the ring leaves it unchanged.
- `node_for(ring, key)` returns the node that owns `key`: the node of the first
  point at or after the key's position on the ring, going clockwise and
  wrapping from the last point back to the first. It returns none on an empty
  ring.

Positions are 64-bit hashes. Hash a node's `i`-th point as `"node#i"`, and a
key as itself, over its code points, not its UTF-8 bytes: FNV-1a from the
standard offset basis, with the result spread by two multiplications folded in
with an exclusive or, so that similar names land far apart.

The ring passed in is never changed. Adding and removing nodes in any order
give the same owners for the same set of nodes.

---

Solution: [`consistent_hashing.mi`](consistent_hashing.mi) · Tests: [`consistent_hashing_test.mi`](consistent_hashing_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
