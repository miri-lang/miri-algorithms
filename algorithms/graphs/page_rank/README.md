# PageRank in Miri

PageRank scores every page of a network of links by its importance: a page
ranks high when many pages link to it, and especially when highly ranked pages
link to it. Search engines used it to order results, and the same measure
ranks papers by citation or accounts by influence. It is computed by power
iteration: start every page with the same rank, pass the ranks along the links
again and again, and stop when the ranks no longer change.

The network is given as adjacency lists of links: `links[p]` is the list of
pages that page `p` links to, with the pages numbered `0` to
`links.length() - 1`. A page appears in the list once for each link to it, so
a repeated page counts as several links. A page may link to itself. A page
with no links out is called dangling: its rank cannot be passed on, so it is
shared out evenly over every page.

Write `page_rank(links, damping, tolerance)`, which returns a list of floats
holding one rank per page. The `damping` factor is the probability that a
reader follows a link rather than jumping to a page at random; it is commonly
set to `0.85` and must be at least `0` and below `1`. The iteration stops when
no rank changes by more than `tolerance`, a positive number. The ranks are not
negative and add up to `1`, up to rounding. An empty network has no ranks. An
invalid damping factor or tolerance stops the program.

The iteration runs in O(I × (V + E)) time for I rounds, where I grows as the
tolerance shrinks.

---

Solution: [`page_rank.mi`](page_rank.mi) · Tests: [`page_rank_test.mi`](page_rank_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
