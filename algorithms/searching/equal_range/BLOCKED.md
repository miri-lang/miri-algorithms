# `assert_eq` on a tuple stops the compiler with an internal error

`equal_range` returns its two positions as an optional pair, and the tests
compare that result with `assert_eq`. Tuples compare correctly with `==`, but
any `assert_eq` whose arguments are tuples, plain or optional, fails to build
with MER_CG_008 ("internal compiler error: ... Cannot convert type 'Tuple(int, int)' to String in formatted string"), raised while
building the assertion's failure message. `miri check` reports the same
error, so the test file never runs. `assert_eq` should accept any two values
that compare with `==` and show them when they differ, or refuse the call
with an ordinary diagnostic, never an internal error.

```miri
use system.testing.{assert_eq}

@test
fn plain_pair()
    assert_eq((1, 3), (1, 3))
```
