# Mandelbrot escape counts in Miri

The Mandelbrot set is a region of the complex plane drawn by the escape-time
method, also called escape-time colouring: for each point `c`, iterate
`z = z * z + c` from `z = 0` and count the steps before `z` grows too large to
return. A point whose sequence never grows is taken to lie in the set. The
count, called the escape count, is what a picture of the set is coloured by.
Write the computation in the Miri programming language, a statically typed,
natively compiled programming language with first-class GPU programming.

A picture is a grid of `width` columns and `height` rows of pixels that samples
a rectangle of the plane, a `Region`. Real parts run from `real_min` to
`real_max` across the columns, and imaginary parts from `imaginary_min` to
`imaginary_max` down the rows, in that order. Each pixel samples the point at
its centre. The program provides:

- `escape_count(real, imaginary, max_iterations)`, which returns the number of
  steps of `z = z * z + c`, starting from `z = 0`, taken while `|z|` stays at
  most 2, up to `max_iterations`. A result equal to `max_iterations` means the
  point did not escape within the cap and is taken to be inside the set. A
  point of magnitude greater than 2 escapes at the first step, so its count is
  1.
- `escape_counts(width, height, region, max_iterations)`, which returns the
  escape count of every pixel as a list of `width * height` integers, stored
  row by row: the pixel in column `x` and row `y` is at index `y * width + x`.
  It returns `Result.Err` when the width or height is negative or
  `max_iterations` is below 1. A width or height of 0 gives an empty list.

Every count lies from 1 up to `max_iterations`. When the region is symmetric
about the real axis (its imaginary parts run from `-h` to `h`), the picture is
symmetric about that axis too, so the row at `y` matches the row at
`height - 1 - y`.

The cost is O(w × h × n) time in the worst case, for a picture of `w` by `h`
pixels and a cap of `n` iterations, and O(w × h) space for the counts.

What is parallel about this formulation: the escape count of one pixel does not
depend on any other pixel, so all the pixels can be computed at the same time.
Each pixel's iteration is still a sequential chain of steps, since every step
needs the one before it, but that chain is short next to the picture. A solution
computes the whole picture as one pass per pixel, each pass writing only its own
entry of the output.

---

Solution: [`mandelbrot_escape_counts.mi`](mandelbrot_escape_counts.mi) · Tests: [`mandelbrot_escape_counts_test.mi`](mandelbrot_escape_counts_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
