# A match whose first arm is None is refused when a later arm is Some

A `match` that yields an optional, with `None` in its first arm and
`Some(value)` in a later one, is refused with MER_TYP_002 ("Match branch types
mismatch: expected void?, got int?"), even where the type of the whole match is
declared, as the return type of a function or the type of a `let`. The first
arm fixes the type as `void?` and the later arms are checked against it. The
same choice written as `if`/`else` is accepted. The declared type should decide,
or `None` should take the optional a sibling arm names.

```miri
fn first_or_none(flag bool, value int) int?
    match flag
        false: None
        true: Some(value)

fn main()
    println(f"{first_or_none(true, 4) ?? 0}")
```
