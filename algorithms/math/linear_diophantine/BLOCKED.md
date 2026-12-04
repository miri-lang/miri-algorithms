# `assert_eq` on an optional struct stops the compiler with an internal error

`linear_diophantine` returns one solution as a `Solution?`, and the tests
compare it with `assert_eq` against `Some(Solution(...))` or `None`. The
solution checks clean, but the compiler stops on the test file with
MER_CG_008, an internal codegen error: "... Cannot convert type 'Solution' to
String in formatted string". No test in the file is built. Comparing the same
values with `==` works. `assert_eq` should compare two optional structs and
pass or fail like any other value, or the type checker should refuse the call
with a diagnostic of its own; an internal error is neither.

```miri
use system.testing.{assert_eq}

struct Solution
    x int
    y int

@test
fn optional_structs_compare()
    assert_eq(Some(Solution(4, -1)), Some(Solution(4, -1)))
```
