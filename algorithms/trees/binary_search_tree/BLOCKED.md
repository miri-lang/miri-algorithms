# An `if`/`else` that ends a match arm's block is refused as producing no value

A match arm whose block ends in an `if`/`else` expression should have that
expression's value. The compiler refuses the program with `MER_TYP_002`
("this expression produces no value: its type is `void`"), and reports it at
line 1, column 1 instead of at the arm. The same `if`/`else` as the last
expression of a function body is accepted.

`insert` and `contains` are written this way. With an explicit `return` on
every branch the program compiles and all of its tests pass.

## Minimal repro

```miri
use system.io

fn pick(candidate int?, bound int) int
    match candidate
        None: 0
        Some(value)
            if value < bound: 1
            else: 2

fn main()
    println(f"{pick(Some(3), 5)}")
```
