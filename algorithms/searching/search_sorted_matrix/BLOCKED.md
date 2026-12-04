# `assert_eq` on a tuple stops the compiler with an internal error

The tests compare the position the search returns, a `(row, column)` pair or
`None`, with `assert_eq`. The compiler stops on every such call with
MER_CG_008, an internal codegen error: "... Cannot convert type 'Tuple(int, int)' to String in formatted string". It happens for a plain
tuple as well as an optional one, and no test in the file is built. Comparing
the same values with `==` works. `assert_eq` should compare two tuples and
pass or fail like any other value, or the type checker should refuse the call
with a diagnostic of its own.

```miri
use system.testing.{assert_eq}

@test
fn plain_pair()
    assert_eq((1, 2), (1, 2))
```
