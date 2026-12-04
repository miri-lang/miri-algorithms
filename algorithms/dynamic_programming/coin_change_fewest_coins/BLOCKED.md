# `assert_eq` on an optional list stops the compiler with an internal error

The tests compare the coins the solution returns, a `[int]?` that is `None`
when the amount cannot be made, with `assert_eq`, against `Some(List(...))`
and against `None`. The compiler accepts the solution but stops on the test
file with MER_CG_008, an internal codegen error: "Cannot convert type 'List'
to String in formatted string", raised while building the assertion's
failure message. Comparing the same values with `==` works. `assert_eq`
should compare two optional lists, and show them when they differ, or the
type checker should refuse the call with a diagnostic of its own.

```miri
use system.collections.list
use system.testing.{assert_eq}

fn nothing() [int]?
    None

@test
fn optional_lists_compare()
    assert_eq(nothing(), None)
```
