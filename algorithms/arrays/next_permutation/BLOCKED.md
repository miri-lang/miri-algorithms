# `assert_eq` on an optional list stops the compiler with an internal error

`next_permutation` returns the next arrangement as an optional list, and the
tests compare it with `assert_eq`. The compiler accepts the solution, but
stops on the test file with MER_CG_008, an internal codegen error: "... Cannot
convert type 'List' to String in formatted string", so none of its tests is
built. Comparing the same values with `==` works, and `assert_eq` on a plain
list works. `assert_eq` should compare two optional lists and show them when
they differ, or the type checker should refuse the call with a diagnostic of
its own; an internal error is neither.

```miri
use system.collections.list
use system.testing.{assert_eq}

@test
fn optional_lists_compare()
    assert_eq(Some(List([1, 2])), Some(List([1, 2])))
```
