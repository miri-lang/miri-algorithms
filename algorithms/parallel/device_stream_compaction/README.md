# GPU stream compaction in Miri

Stream compaction, also called filtering or packing, keeps the elements of an
array that pass a test and closes the gaps the others leave. One loop does it in
order, because each kept element goes right after the last one. On a graphics
processor every element has its own thread, so a thread must learn where its
element goes without waiting for the threads before it. Write it in the Miri
programming language, a statically typed, natively compiled programming language
with first-class GPU programming.

The task is one function on a fixed-size array of 32-bit integers, which runs on
the device:

- `device_stream_compaction(values, keep)` takes an array of `Size` elements,
  where `Size` is a value parameter, and a function from an element to a
  boolean. It returns a list of the elements for which `keep` is true, in the
  order they have in the array.

When `keep` is true for no element, or the array has none, the list is empty.
When it is true for every element, the list holds all of them. Equal elements
are all kept or all dropped. `keep` depends on its argument alone. The array
passed in is never changed.

The work has three stages. The first marks each element 1 or 0. The second takes
the prefix sums of the marks, so that each kept element knows how many are kept
up to and including it, which is its rank. The third writes each kept element to
the place one below its rank.

The number of kept elements is known only when the program runs, but a device
buffer has a fixed size. The output buffer is therefore as long as the input,
and the last rank tells the host how many of its places were written.

The cost is O(n log n) additions in total, in a number of launches that grows
with the logarithm of n, and O(n) memory on the device.

---

Solution: [`device_stream_compaction.mi`](device_stream_compaction.mi) · Tests: [`device_stream_compaction_test.mi`](device_stream_compaction_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
