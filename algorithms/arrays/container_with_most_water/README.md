# Container with most water in Miri

Write `container_with_most_water(heights)`. The list gives the heights of
vertical lines standing one unit apart, in order. Any two lines, together with
the ground between them, form a container that holds water up to the shorter
of the two. Return the most water such a container can hold: the largest
`min(heights[i], heights[j]) * (j - i)` over every pair `i < j`. The problem
is also known as the maximum-area container problem.

Every height is zero or more. Fewer than two lines hold nothing, so the
answer is zero. The solution takes O(n) time and O(1) extra space, and leaves
the list passed in as it was.

---

Solution: [`container_with_most_water.mi`](container_with_most_water.mi) · Tests: [`container_with_most_water_test.mi`](container_with_most_water_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
