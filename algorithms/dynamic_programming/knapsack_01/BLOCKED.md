# `assert_eq` on a struct that holds a list stops the compiler with an internal error

The tests compare the `Packing` the solution returns, a struct holding the
best value and a list of the chosen positions, with `assert_eq`. The compiler
accepts the solution but stops on the test file with MER_CG_008, an internal
codegen error: "Cannot convert type 'List' to String in formatted string",
raised while building the assertion's failure message. A struct of plain
numbers compares fine, and so do two such structs with `==`. `assert_eq`
should compare two structs that hold lists, and show them when they differ, or
the type checker should refuse the call with a diagnostic of its own.

```miri
use system.collections.list
use system.testing.{assert_eq}

struct Packing
    value int
    chosen [int]

@test
fn structs_holding_a_list_compare()
    assert_eq(Packing(1, List([2])), Packing(1, List([2])))
```
