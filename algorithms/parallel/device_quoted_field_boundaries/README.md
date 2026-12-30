# GPU quoted field boundaries in Miri

In a comma-separated record, a CSV line, a field that contains a comma is
written in quotes, and that comma separates nothing. So a program that splits
the record must know, at each comma, whether it is inside quotes, which depends
on every quote mark before it. On a graphics processor all bytes are judged at
once, with a running exclusive-or in place of a loop that remembers. Write it in
the Miri programming language, a statically typed, natively compiled programming
language with first-class GPU programming.

The task is one function on a fixed-size array of bytes, which runs on the
device:

- `device_quoted_field_boundaries(bytes)` takes one record as an array of `Size`
  bytes, where `Size` is a value parameter, and returns a list of the positions
  of the commas that are outside quotes, in ascending order.

A byte is inside quotes when the number of quote marks up to it is odd. This one
rule covers the details of the format:

- A quote mark written twice inside a quoted field, which stands for a single
  quote mark, leaves the field open.
- A newline inside quotes is part of the field. The record is taken as one, so a
  newline outside quotes is an ordinary byte too.
- A quote that is never closed puts every later byte inside quotes.

A record with no comma outside quotes gives an empty list, as does a record of no
bytes. A record of only commas has a separator at every byte.

Exclusive-or is associative, so the running value at every byte is found in a
number of rounds that grows with the logarithm of the length, exactly as a prefix
sum is. A prefix sum over the separators then gives each of them its place in the
list, and the last sum is the length of the list.

The cost is O(n log n) operations in total, in O(log n) launches of n threads
each, and O(n) memory on the device.

---

Solution: [`device_quoted_field_boundaries.mi`](device_quoted_field_boundaries.mi) · Tests: [`device_quoted_field_boundaries_test.mi`](device_quoted_field_boundaries_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
