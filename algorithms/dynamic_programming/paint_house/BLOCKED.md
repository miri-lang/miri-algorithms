# `assert_eq` on an optional list stops the compiler with an internal error

The tests compare the painting `cheapest_painting` returns, a `[int]?` that
is `None` when no painting is allowed, with `assert_eq`. The compiler accepts
the solution but stops on the test file with MER_CG_008, an internal codegen
error: "... Cannot convert type 'List' to String in formatted string", so
none of its tests is built. Comparing the same values with `==` works.
`assert_eq` should compare two optional lists and pass or fail like any
other value, or the type checker should refuse the call with a diagnostic of
its own; an internal error is neither.

```miri
use system.collections.list
use system.testing.{assert_eq}

@test
fn optional_lists_compare()
    let found [int]? = Some(List([1]))
    assert_eq(found, Some(List([1])))
```
