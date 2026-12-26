# Largest rectangle in a histogram in Miri

A histogram is a row of bars of given heights, drawn side by side, and the
largest rectangle in it is the one of greatest area that fits under the bars.
Such a rectangle spans some run of consecutive bars, and its height is the
height of the shortest bar in that run. The problem comes up whenever the
rectangle of a region must be found, for example in the widest empty block of
a grid, and it is also called the largest rectangle under a histogram.

Write `largest_rectangle(heights)` for the Miri programming language, a
statically typed, natively compiled programming language with first-class GPU
programming. It takes the heights of the bars from left to right as a list of
integers, and returns the largest rectangle as a `Rectangle` with four fields:
`left` and `right`, the bounds of the bars it covers, where `left` is the first
bar and `right` is the first bar after it, so the width is `right - left`;
`height`, the height of the rectangle; and `area`, which is `height` times the
width. The histogram `[2, 1, 5, 6, 2, 3]` gives the rectangle with bounds 2 and
4, height 5 and area 10: the two bars of height 5 and 6.

When several rectangles share the largest area, the one that ends first, the
smallest `right`, is returned, and among those the one that starts first. The
histogram `[3, 1, 3]` therefore gives the first bar, not the wider rectangle
over all three.

An empty histogram, and one whose bars are all zero, has no rectangle of
positive area, and the function returns `None`. A negative height is not a bar,
and the program stops. The histogram is not changed.

The method runs in O(n) time for n bars. It scans the bars once, keeping a stack
of the positions of the bars whose rectangles are still open. Each bar is pushed
and popped once, and the rectangle of a bar is settled when it is popped: the
bar that arrives then is the first to its right that is not taller, and the bar
below it on the stack is the first to its left that is shorter. The stack uses
O(n) space.

---

Solution: [`largest_rectangle_in_histogram.mi`](largest_rectangle_in_histogram.mi) · Tests: [`largest_rectangle_in_histogram_test.mi`](largest_rectangle_in_histogram_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
