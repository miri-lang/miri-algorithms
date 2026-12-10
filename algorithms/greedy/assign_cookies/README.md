# Assign cookies in Miri

Some children are each to get at most one cookie. A child with greed factor
g is contented by a cookie of size g or larger; a smaller cookie does not
content them, and each cookie can go to only one child. Hand the cookies out
so that as many children as possible are contented.

Write `content_children(greed, sizes)`, where `greed` lists the children's
greed factors and `sizes` the cookies' sizes, returning the largest number
of children that can be contented.

- Both lists are in no particular order, and either may be empty: with no
  children or no cookies, nobody is contented.
- Equal values may repeat in both lists; a cookie exactly as big as a
  child's greed contents that child.
- Children with greed 1, 2 and 3 and two cookies of size 1 give 1; children
  with greed 1 and 2 and cookies of sizes 1, 2 and 3 give 2.
- Use the greedy rule: give the cookies out smallest first, each to the
  least greedy child still waiting if it is big enough for them. The running
  time is O(n log n + m log m) for n children and m cookies.
- The caller's lists are left as they were.

---

Solution: [`assign_cookies.mi`](assign_cookies.mi) · Tests: [`assign_cookies_test.mi`](assign_cookies_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
