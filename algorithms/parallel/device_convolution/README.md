# One-dimensional convolution on the GPU in Miri

Convolution combines a signal with a short kernel of weights: each output
sample is a weighted sum of the input samples around it, with the kernel laid
over the signal and centred on that sample. It is the workhorse of smoothing,
edge detection and filtering, and in signal processing it is the operation
behind a finite impulse response filter. Each output sample depends only on the
input, so every sample can be computed by its own GPU thread. Write it in the
Miri programming language, a statically typed, natively compiled programming
language with first-class GPU programming.

The task is one function, `convolve(signal, kernel)`, that takes an `f32` signal
and an `f32` kernel, both fixed-size arrays, and returns a new array of `f32`
with the same length as the signal.

Sample `i` of the result is the sum, over the kernel taps `j`, of
`kernel[j] * signal[i + centre - j]`, where `centre` is `(taps - 1) / 2` in
integer division. A kernel with an odd number of taps is therefore centred
exactly on its middle tap. With an even number of taps the centre is the tap
just before the middle. A kernel with one tap scales the signal.

Samples beyond either end of the signal count as zero, so the result has the
same length as the signal and no sample is dropped at the edges. A kernel may
be longer than the signal. The signal and the kernel passed in are not changed.

The cost is O(samples * taps) multiplications and additions in all, and each
output sample is independent of the others.

---

Solution: [`device_convolution.mi`](device_convolution.mi) · Tests: [`device_convolution_test.mi`](device_convolution_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
