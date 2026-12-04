# `miri fmt` refuses a block-bodied closure passed as a call argument

The tests pass a closure whose body is a block to `find_index`, to check that
the predicate is not called again after the first match. `miri check` and
`miri test` accept the file and every test passes, but `miri fmt` refuses it
with MER_BLD_018 ("the canonical text does not parse back: Expected an end of
statement, but found )"): it renders the closing parenthesis of the call on
the closure's last line, a form the parser refuses. The formatter should
accept the file and leave the closing parenthesis on its own line, the one
layout that parses.

```miri
fn apply(f fn(int) int) int
    f(1)

fn main()
    let x = apply(fn(n int) int
        let doubled = n * 2
        doubled + 1
    )
    let y = x
```
