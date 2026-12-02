# A tuple bound by `Some((low, high, depth))` in a `match` reads as zeros

The program compiles and `miri check` reports nothing, but a `match` arm that
binds the parts of a tuple inside a variant pattern, such as
`Some((low, high, depth))`, binds every name to `0`. Every range that is
read from the stack is then wrong, so most tests fail. The same tuple bound as
a whole with `Some(range)`, then read as `range.0`, `range.1` and `range.2`,
holds the right values.

## What happens and what should

`miri run` on the repro prints `nested 0 0 0`. It should print
`nested 7 8 9`, the parts of the tuple `Some((7, 8, 9))` holds. No diagnostic
code is reported: the miscompile is silent.

## Minimal repro

```miri
use system.io

fn main()
    let bound = Some((7, 8, 9))
    match bound
        Some((x, y, z)): println(f"nested {x} {y} {z}")
        None: println("none")
```
