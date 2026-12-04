# Reservoir sampling in Miri

Write `reservoir_sample(items, k, random_below)`, which chooses `k` elements
of a sequence uniformly at random in a single pass from the front, without
knowing in advance how long the sequence is: every subset of `k` elements must
be equally likely. This is reservoir sampling, Vitter's Algorithm R.

When the sequence holds no more than `k` elements, all of them are returned in
their order. `k` must not be negative; a sample of zero is empty. The source
of randomness is a function passed in by the caller: `random_below(bound)`
returns an integer from 0 to `bound - 1`. The sampler calls it once for every
element after the first `k`, with the bounds k + 1, k + 2 and so on, and the
sample is uniform whenever the source is; passing it in makes the sampler
repeatable under test. The function works for any element type, runs in O(n)
time and keeps only the O(k) elements of the reservoir. The list passed in is
left as it was.

---

Solution: [`reservoir_sampling.mi`](reservoir_sampling.mi) · Tests: [`reservoir_sampling_test.mi`](reservoir_sampling_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
