# `assert_eq` on an optional tuple stops the compiler with an internal error

`goldbach_partition` returns its two primes as an optional pair, and the
tests compare that result with `assert_eq`. The compiler accepts the
solution, but stops on the test file with MER_CG_008, an internal codegen
error ("Cannot convert type 'Tuple(int, int)' to String in formatted
string"), so no test in the file is built. Comparing the same values with
`==` works. `assert_eq` should compare two optional tuples and pass or fail
like any other value, or the type checker should refuse the call with a
diagnostic of its own, never an internal error.

```miri
use system.testing.{assert_eq}

@test
fn pairs_compare()
    assert_eq(Some((3, 5)), Some((3, 5)))
```
