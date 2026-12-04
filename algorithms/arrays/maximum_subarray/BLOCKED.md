# `assert_eq` on an optional struct stops the compiler with an internal error

`maximum_subarray` returns a `Subarray?`, and the tests compare it with
`assert_eq(maximum_subarray(items), Some(Subarray(...)))`. The solution
compiles, but the test file stops with MER_CG_008, an internal compiler
error: "... Cannot convert type 'Subarray' to String in formatted string",
raised while building the assertion's failure message. Comparing the same
values with `==` works, and every test passes that way. `assert_eq` should
compare two optional structs and show them when they differ, or the type
checker should refuse the call with a diagnostic of its own.

```miri
use system.testing.{assert_eq}

struct Span
    start int
    end int

@test
fn probe()
    assert_eq(Some(Span(start: 1, end: 2)), Some(Span(start: 1, end: 2)))
```
