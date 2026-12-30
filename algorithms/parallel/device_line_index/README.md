# GPU line index in Miri

A line index lists where every line of a text starts. An editor, a log viewer or
a compiler builds one so that it can jump to line 5000 without reading the 4999
before it. Reading the text once from the front is the direct way to build it.
On a graphics processor every byte has its own thread, and all lines are found
at once. Write it in the Miri programming language, a statically typed, natively
compiled programming language with first-class GPU programming.

The task is one function on a fixed-size array of bytes, which runs on the
device:

- `device_line_index(bytes)` takes an array of `Size` bytes, where `Size` is a
  value parameter, and returns a list of the positions at which a line starts, in
  ascending order. Element `k` is the start of line `k`, counting from 0.

A line ends with a newline, byte 10, which belongs to the line it ends. So:

- The first byte of the text starts a line, and so does every byte that follows
  a newline.
- A newline at the very end starts no further line.
- An empty line starts at its own newline, and a text of only newlines has a line
  at every byte.
- A text without a newline is one line. A text of no bytes has no lines.
- A carriage return is a byte like any other.

Whether a byte starts a line can be read from the byte before it. Where its
position goes in the list cannot: that is the number of lines that start before
it, which a prefix sum over the starts gives to every byte. The last sum is the
number of lines, and so the length of the list.

The cost is O(n log n) additions in total, in a number of launches that grows
with the logarithm of n, and O(n) memory on the device.

---

Solution: [`device_line_index.mi`](device_line_index.mi) · Tests: [`device_line_index_test.mi`](device_line_index_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
