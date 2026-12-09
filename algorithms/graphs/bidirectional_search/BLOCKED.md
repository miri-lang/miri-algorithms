# An `if` statement after a multi-line `if`/`else` value is read as part of that value

A `let` (or an assignment) whose value is an `if` written over several lines,
with its branches as indented blocks, cannot be followed by an `if`
statement: the parser carries on reading the next `if` as if it continued
the value. A one-line `if` after it is refused with `MER_PAR_001` ("Expected
an expression, but found :"); an `if` with a block below it is accepted, but
the binding is then unknown inside its condition (`MER_TYP_034`, "Undefined
variable"). Any other statement in that place is read correctly. The value
should end where its `else` block ends, and the `if` after it should be a
statement of its own.

```miri
fn pick(flag bool) int
    let value = if flag
        1
    else
        2
    if value > 1: return 0
    value

fn main()
    println(f"{pick(true)}")
```
