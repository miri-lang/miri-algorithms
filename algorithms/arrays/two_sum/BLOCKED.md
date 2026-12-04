# `assert_eq` on an optional tuple stops the compiler with an internal error

`two_sum` returns the indices of the pair as an optional tuple, and the tests
compare that result with `assert_eq`. The solution compiles, but the test file
does not: every such call stops with MER_CG_008, an internal codegen error
("... Cannot convert type 'Tuple(int, int)' to String in formatted string").
Comparing the same values with `==` works. `assert_eq` should compare two
optional tuples and show both when they differ, or the type checker should
refuse the call with a diagnostic of its own, never an internal error.

```miri
use system.testing.{assert_eq}

@test
fn tuples_compare()
    assert_eq(Some((1, 4)), Some((1, 4)))
```
