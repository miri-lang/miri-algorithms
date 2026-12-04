# Memoized Fibonacci in Miri

Compute Fibonacci numbers by top-down dynamic programming, also called
memoization: follow the recurrence F(n) = F(n - 1) + F(n - 2), with F(0) = 0
and F(1) = 1, by plain recursion, but remember every value in a map the first
time it is computed and look it up every time after that.

- A class `FibonacciMemo` holds the map. Its `fibonacci(n)` returns F(n), and
  its `computed()` returns how many values it has computed by addition so
  far. Each value is computed at most once per memo, however many times it is
  asked for and however it is reached in the recursion; F(0) and F(1) are
  given, not computed.
- A function `fibonacci(n)` answers one question with a fresh memo.
- F(92) is the largest Fibonacci number that fits in an `int`; expose that
  bound as the constant `LARGEST_FIBONACCI_INDEX` and accept `n` from 0 to it.
- The first question up to n costs O(n) additions; a value already known
  costs one lookup.

---

Solution: [`fibonacci_memoized.mi`](fibonacci_memoized.mi) · Tests: [`fibonacci_memoized_test.mi`](fibonacci_memoized_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
