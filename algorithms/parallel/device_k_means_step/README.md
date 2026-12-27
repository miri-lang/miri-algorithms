# One k-means step on the GPU in Miri

k-means clustering, also called Lloyd's algorithm when the step is repeated,
splits points into k groups by alternating two moves: assign each point to its
nearest centre, then move each centre to the mean of the points assigned to it.
One such step is independent for every point and for every centre, so it maps
onto the GPU as two launches. The method was described by Stuart Lloyd, and the
name k-means comes from the k centres it maintains. Write it in the Miri
programming language, a statically typed, natively compiled programming language
with first-class GPU programming.

The task is one function, `k_means_step`, for points in the plane. It takes:

- the points as two `f32` arrays of the same length, `xs` and `ys`, one entry
  per point;
- the centres as two `f32` arrays, `centre_xs` and `centre_ys`, one entry per
  centre.

It returns the new centres as two arrays, `(next_xs, next_ys)`, in the order of
the given centres. Each point is assigned to the centre nearest to it by
squared Euclidean distance. Each centre then moves to the mean of the points
assigned to it.

Edge cases follow from the rules above and are part of the contract. A tie in
distance goes to the centre with the lower index. A centre that no point is
assigned to keeps its position, rather than being moved to nowhere. A centre
already at the mean of its points stays where it is. The points and centres
passed in are not changed. Both arrays of points must have the same length, and
there must be at least one point and one centre, since a device array is never
empty.

The function does not choose the starting centres, and it runs one step only;
repeating it until the centres stop moving is the caller's choice.

The cost is O(points * centres) for the assignment and O(points * centres) for
the update, so one step is O(points * centres) work spread over the threads.

---

Solution: [`device_k_means_step.mi`](device_k_means_step.mi) · Tests: [`device_k_means_step_test.mi`](device_k_means_step_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
