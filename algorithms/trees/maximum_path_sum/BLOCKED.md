# A `None` in a tuple that is a match arm is refused as `void?`

In a `match` whose arms return the tuple type `(int, int?)`, an arm written
`(0, None)` is refused with MER_TYP_002: "Match branch types mismatch: expected
Tuple(int, void?), got Tuple(int, int?)". The `None` takes the type `void?`
rather than the `int?` the function declares, so the arm and the function's
return type disagree. The same tuple is accepted as the body of an `if` arm,
as the whole body of a function, and when the `None` is first bound by a typed
`let`. The arm should be checked like those: the declared return type gives
the expected type to every arm of a `match`, so `None` takes `int?` from it.

```miri
fn measure(tree int) (int, int?)
    match tree
        0: (0, None)
        _: (1, Some(1))

fn main() int
    0
```
