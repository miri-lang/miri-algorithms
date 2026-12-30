# GPU lexer state by scan in Miri

A lexer reads a text through a finite automaton: a quote opens a string only
when the automaton is in code, and closes one only when it is in a string. The
state after each byte depends on the state before it, which looks like work that
must go in order. It does not have to: W. Daniel Hillis and Guy L. Steele Jr.
showed that an automaton can be run as a prefix sum, or scan, whose addition is
the composition of transitions. Write it in the Miri programming language, a
statically typed, natively compiled programming language with first-class GPU
programming.

The task is a type for the states and one function on a fixed-size array of
bytes, which runs on the device:

- `State` is one of `Code`, `Text` (inside a string), `Escape` (inside a string,
  just after a backslash) and `Comment`.
- `device_lexer_state_by_scan(bytes)` takes an array of `Size` bytes, where
  `Size` is a value parameter, and returns a list of `Size` states: element `i`
  is the state after byte `i`.

The automaton starts in code and has these moves. Any byte that is not named
leaves the state as it is.

- In code, a quote `"` opens a string and a hash `#` opens a comment.
- In a string, a quote closes it, back to code, and a backslash leads to the
  escape.
- After an escape, any byte at all leads back into the string.
- In a comment, a newline leads back to code.

So an escaped quote does not close its string, a hash in a string opens no
comment, a quote in a comment opens no string, and a string that is never closed
runs to the end of the text, across lines. A text of no bytes gives an empty
list.

Turn every byte into a transition, a table with the state after it for each
state before it. Two tables that follow each other compose into one, and in
rounds of doubling distance each byte's table comes to stand for all the bytes
up to it. The entry for code in that table is the state after the byte.

The cost is O(n log n) compositions in total, in ceil(log₂ n) + 1 launches of n
threads each, and O(n) memory on the device, for two buffers of one table per
byte.

---

Solution: [`device_lexer_state_by_scan.mi`](device_lexer_state_by_scan.mi) · Tests: [`device_lexer_state_by_scan_test.mi`](device_lexer_state_by_scan_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
