# `assert_eq` on a tuple stops the compiler with an internal error

The tests compare the pair of indices the solution returns, a `(int, int)?`,
with `assert_eq`. The compiler accepts the solution, but stops on the test
file with MER_CG_008, an internal codegen error: "Cannot convert type
'Tuple(int, int)' to String in formatted string". It is the same for a bare
tuple, without the optional. `assert_eq` should compare two tuples as it
compares two lists, or the type checker should refuse the call with a
diagnostic; an internal error is neither.

```miri
use system.testing.{assert_eq}

@test
fn tuples_compare()
    assert_eq((1, 4), (1, 4))
```
