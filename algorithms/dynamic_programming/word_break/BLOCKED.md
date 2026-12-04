# `assert_eq` on an optional list stops the compiler with an internal error

`word_break` returns the words it cuts the text into as an optional list, and
the tests compare that result with `assert_eq`, against `None` as well as
against `Some(List(...))`. The compiler accepts the solution, but stops on the
test file with MER_CG_008, an internal codegen error: "... Cannot convert type
'List' to String in formatted string", raised while building the assertion's
failure message. No test in the file is built. `assert_eq` should compare two
optional lists as it compares two lists, or the type checker should refuse the
call with a diagnostic of its own.

```miri
use system.collections.list
use system.testing.{assert_eq}

fn find(target int) [int]?
    if target < 0: return None
    Some(List([target]))

@test
fn absent_is_none()
    assert_eq(find(-1), None)
```
