# Golden-section search in Miri

Golden-section search finds the minimum of a unimodal function on an interval:
a function that falls to one lowest point and rises after it, with no other
dips. It is the one-dimensional counterpart of bisection, and it needs no
derivative. Two interior points split the interval in the golden ratio, and
the function is compared at them. Whichever side holds the lower value keeps
the minimum, and the other side is dropped. The golden ratio makes one of the
two interior points of the new interval coincide with the old one, so each step
evaluates the function only once. The method is also called the golden-ratio
search.

Write `golden_section_search(f, low, high, tolerance)`. `f` is a function from
`float` to `float`, and `low`, `high` and `tolerance` are `float`s. It returns
`Result<float, String>`:

- The point `x` in `[low, high]` where `f` is smallest, to within `tolerance`:
  the midpoint of the final interval, which is at most `tolerance / 2` from the
  true minimum.
- A minimum at an end is found at that end, within the tolerance.
- `Result.Err` when `low` is not below `high`, or when `tolerance` is not
  positive.

To find a maximum, search for the minimum of the negated function, as in
`golden_section_search(fn(x float) float: -g(x), low, high, tolerance)`.

Near a smooth minimum, `f` cannot tell nearby points apart beyond about the
square root of the float precision, so the position found is good only to about
1e-8 times its size there. A tolerance below that stops the search without
making the answer more exact.

The cost is one evaluation of `f` per step, and the interval shrinks by a factor
of 0.618 at each step. `f` and the interval are not changed.

---

Solution: [`golden_section_search.mi`](golden_section_search.mi) · Tests: [`golden_section_search_test.mi`](golden_section_search_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
