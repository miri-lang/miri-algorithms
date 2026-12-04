# Stock span in Miri

Given the price of a stock on each of a run of days, write
`stock_spans(prices)`, which returns the span of every day: the number of
consecutive days, ending with that day and counting it, on which the price
was not higher than that day's price. This is the stock span problem.

The result has one span per day, in order, and every span is at least one.
A day with the same price as an earlier one extends its span past it; a
higher price stops it. An empty list of prices gives no spans. The function
works for any price type that can be compared, whole or fractional, and it
must run in O(n) time: counting back from every day, O(n^2) in the worst
case, is too slow. The list passed in is left as it was.

---

Solution: [`stock_span.mi`](stock_span.mi) · Tests: [`stock_span_test.mi`](stock_span_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
