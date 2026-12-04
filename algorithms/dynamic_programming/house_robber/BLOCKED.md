# `assert_eq` on a struct that holds a list stops the compiler with an internal error

The tests compare the `Robbery` the solution returns, a struct holding the
total and the list of houses taken, with `assert_eq`. The compiler accepts
the solution, but stops on the test file with MER_CG_008, an internal
codegen error: "... Cannot convert type 'List' to String in formatted
string", raised while building the assertion's failure message. A struct
whose fields are all numbers or strings compares fine; one with a field that
is a list, a struct or a tuple does not. Comparing the same values with `==`
works. `assert_eq` should compare the two structs and show them when they
differ, or the type checker should refuse the call with a diagnostic of its
own; an internal error is neither.

```miri
use system.collections.list
use system.testing.{assert_eq}

struct Robbery
    total int
    houses [int]

@test
fn structs_holding_lists_compare()
    assert_eq(Robbery(total: 4, houses: List([0, 2])), Robbery(total: 4, houses: List([0, 2])))
```
