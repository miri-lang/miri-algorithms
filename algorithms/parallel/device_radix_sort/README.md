# Radix sort of u32 keys on the GPU in Miri

A radix sort orders keys by their digits rather than by comparing them. The
least-significant-digit variant sorts the whole list once per digit, from the
lowest digit up, and each pass keeps the order the earlier passes gave to keys
with equal digits. The method predates electronic computers, since punched-card
sorters used it, and it is still the basis of many parallel sorts. Write it in
the Miri programming language, a statically typed, natively compiled programming
language with first-class GPU programming.

The task is one function, `radix_sort(keys)`, on a fixed-size array of `u32`
keys, which returns a new array of the same length holding the keys in
ascending order. The work runs on the GPU, in one launch or a few per pass.

Use one byte of the key per pass, so four passes cover all 32 bits. Each pass
must count the keys with each byte value, turn the counts into the first output
position of each byte value with a prefix sum, and then place every key so that
keys with a smaller byte come first and keys with equal bytes keep the order
they had before the pass. The count should be done with atomic additions.

Edge cases: a single key is returned unchanged; duplicate keys stay together;
keys that are already sorted or in reverse order sort correctly; the smallest
key 0 and the largest key 4294967295 sort at the ends; keys that differ only in
one byte sort by that byte. The keys passed in are not changed. The array has at
least one key, since a device array cannot be empty.

The cost of one pass is O(n) for the counts, a fixed 256 * 256 for the prefix
sums, and O(n) for each output position's search of the input, so O(n^2) per
pass in this form. The space is O(n) for each pass's keys and a fixed 256 counts
and offsets.

---

Solution: [`device_radix_sort.mi`](device_radix_sort.mi) · Tests: [`device_radix_sort_test.mi`](device_radix_sort_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
