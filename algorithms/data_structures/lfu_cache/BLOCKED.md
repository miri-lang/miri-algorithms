# A `match` used as a statement is refused when its arms end in values of different types

`miri check` refuses `lfu_cache.mi` with MER_TYP_002, "Match branch types
mismatch: expected int, got bool", at a `match` whose value nobody reads: one
arm assigns to a map entry, the other calls `Map.remove`, which returns a
`bool`. A `match` in statement position should be accepted whatever its arms
yield, as a plain `if`/`else` with the same two arms already is, and as a
`match` is when one of its arms yields nothing. The `if let ... else` form is
refused the same way.

```miri
use system.collections.list

fn main()
    var items = List([1, 2])
    match items.length() > 1
        true: items.remove(1)
        false: items.remove_at(0)
    println(f"{items.length()}")
```
