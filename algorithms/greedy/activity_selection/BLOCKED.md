# `miri fmt` refuses a file that holds an `if let`

The program compiles and every test passes, but `miri fmt` cannot render an
`if let`: it stops with `MER_PAR_001` ("Expected a body after ':' on this
line, or an indented block on the lines below, but found :"), reported at a
line past the end of the file, and leaves the file as it was, so the solution
cannot be checked against the canonical form.

## Minimal repro

```miri
fn first_or_zero(value int?) int
    if let Some(inner) = value
        return inner
    0
```

`miri check` accepts the file; `miri fmt --check` fails.
