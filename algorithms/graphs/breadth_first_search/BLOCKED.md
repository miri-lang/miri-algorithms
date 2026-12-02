# `miri fmt` refuses a file that holds a `while let` loop

The program compiles and every test passes, but `miri fmt` cannot render a
`while let` loop: it stops with `MER_BLD_019` ("formatting would drop the
comment `while`") and leaves the file as it was, so the solution cannot be
checked against the canonical form.

## Minimal repro

```miri
use system.io

fn main()
    var remaining int? = Some(3)
    while let Some(count) = remaining
        println(f"{count}")
        remaining = Some(count - 1) if count > 1 else None
```

`miri run` prints 3, 2, 1; `miri fmt --check` on the same file fails.
