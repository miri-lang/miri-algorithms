# A conditional expression with Some in one branch and panic in the other is an internal compiler error

An `if`/`else` expression whose one branch is an optional, `Some(n + 1)`, and
whose other branch is a `panic(...)` stops the build with MER_CG_005 ("Internal
codegen error: `_6` is read where a value's bytes are expected, but holds
none"). Here the test that proves no element is computed early writes its rule
this way. The same expression with a plain `int` or `String` branch beside the
panic compiles and runs. It should compile, the panic branch taking the type of
the other.

```miri
fn step(n int) int?
    Some(n + 1) if n < 3 else panic("too far")

fn main()
    println(f"{step(1) ?? 0}")
```
