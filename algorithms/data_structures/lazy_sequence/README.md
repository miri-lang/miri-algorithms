# Lazy sequence in Miri

Write `LazySequence<T>`, a sequence described by its first element and a rule
that computes each next element from the one before, where an element is
computed only when it is asked for. Also called a generator or an on-demand
sequence. It implements the standard `Iterable<T>` trait, so a `for` loop
walks it directly.

- `LazySequence<T>(first, next)` describes the sequence `first`,
  `next(first)`, `next(next(first))`, and so on. `next` returns `None` after
  the last element; a rule that always returns a value describes an endless
  sequence.
- `iterator()` returns a fresh iterator that starts at the first element.
  Walking the same sequence twice, or in two nested loops, gives each walk its
  own position.
- `take(count)` returns the first `count` elements as a list, or all of them
  when the sequence is shorter. A negative count stops the program.

The rule must never be called for an element after the last one asked for: a
loop that stops with `break`, or a `take` of an endless sequence, ends after
computing exactly the elements it used. Each element handed out costs one call
of the rule, and a walk holds only the current element.

---

Solution: [`lazy_sequence.mi`](lazy_sequence.mi) · Tests: [`lazy_sequence_test.mi`](lazy_sequence_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
