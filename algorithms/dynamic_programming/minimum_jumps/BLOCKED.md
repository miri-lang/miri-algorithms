# `assert_eq` on an optional struct stops the compiler with an internal error

The tests compare the `Jumps?` the solution returns, an optional struct
holding the count of jumps and the list of positions, with `assert_eq`. The
compiler accepts the solution, but stops on the test file with MER_CG_008, an
internal codegen error: "... Cannot convert type 'Jumps' to String in
formatted string", raised while building the assertion's failure message.
Comparing the same values with `==` works. `assert_eq` should compare the two
optionals and show them when they differ, or the type checker should refuse
the call with a diagnostic of its own; an internal error is neither.

```miri
use system.collections.list
use system.testing.{assert_eq}

struct Jumps
    count int
    path [int]

@test
fn optional_structs_compare()
    let found Jumps? = Some(Jumps(count: 1, path: List([0, 1])))
    assert_eq(found, Some(Jumps(count: 1, path: List([0, 1]))))
```
