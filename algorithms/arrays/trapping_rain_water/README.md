# Trapping rain water in Miri

Write `trapping_rain_water(heights)`. The list gives the heights of bars, each
one unit wide, standing side by side in order. After rain, water collects in
every dip between bars and spills off both ends. Return the total units of
water held. The water above a bar rises to the lower of the tallest bar on
its left and the tallest bar on its right.

Every height is zero or more. Fewer than three bars hold nothing, and neither
do bars that only rise, only fall, or rise to a single peak. The solution
takes O(n) time and O(1) extra space, and leaves the list passed in as it
was.

---

Solution: [`trapping_rain_water.mi`](trapping_rain_water.mi) · Tests: [`trapping_rain_water_test.mi`](trapping_rain_water_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
