# `assert_eq` on an optional struct stops the compiler with an internal error

`partition_equal_subset_sum` returns the two halves it finds as an optional
`Partition` struct, and the tests compare that result with `assert_eq`,
against `None` as well as against `Some(Partition(...))`. The compiler accepts
the solution, but stops on the test file with MER_CG_008, an internal codegen
error: "... Cannot convert type 'Partition' to String in formatted string",
raised while building the assertion's failure message. No test in the file is
built. `assert_eq` should compare two optional structs as it compares two
structs, or the type checker should refuse the call with a diagnostic of its
own.

```miri
use system.testing.{assert_eq}

struct Span
    start int
    finish int

@test
fn optional_structs_compare()
    let found Span? = Some(Span(1, 2))
    assert_eq(found, Some(Span(1, 2)))
```
