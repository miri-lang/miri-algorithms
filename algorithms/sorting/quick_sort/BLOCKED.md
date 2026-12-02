# A tuple bound by `Some((low, high))` in a `match` reads as zeros

The program compiles and `miri check` reports nothing, but a `match` arm that
binds the parts of a tuple inside a variant pattern, such as
`Some((low, high))`, binds both names to `0`. Every partition that reads
them is wrong, so most tests fail. The same tuple bound as a whole with
`Some(pair)`, then read as `pair.0` and `pair.1`, holds the right values.

## What happens and what should

`miri run` on the repro prints `nested 0 0`. It should print `nested 7 8`,
the parts of the tuple `Some((7, 8))` holds. No diagnostic code is reported:
the miscompile is silent.

## Minimal repro

```miri
use system.io

fn main()
    let bound = Some((7, 8))
    match bound
        Some((x, y)): println(f"nested {x} {y}")
        None: println("none")
```
