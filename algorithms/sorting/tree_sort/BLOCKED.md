# An `if`/`else` that ends a match arm's block is refused as producing no value

`tree_sort` builds its tree with `insert`, and the node arm of `insert` ends in
an `if`/`else` that chooses the subtree to descend into. The compiler refuses
the program with `MER_TYP_002` ("this expression produces no value: its type
is `void`"), and reports it at line 1, column 1 instead of at the arm. The same
`if`/`else` as the last expression of a function body is accepted.

With an explicit `return` on the first branch the program compiles and all of
its tests pass; that workaround was checked in a scratch copy and is not
committed.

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

`miri check` reports `MER_TYP_002`. The program should compile and print 1.
