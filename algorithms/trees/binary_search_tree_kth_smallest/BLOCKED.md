# A bare `None` passed to a generic struct's constructor is typed `void`

Passing a bare `None` to the constructor of a generic struct, as in
`Walk(None, remaining)` inside a function that returns `Walk<int>`, is refused
with MER_TYP_002: the `None` is typed as `void` rather than as the optional
field's type, so the constructed value is `Walk<void>` and does not match the
declared return type. The expected type of the return value should reach the
constructor's arguments, as it does for a typed binding: `let none int? = None`
followed by `Walk(none, remaining)` is accepted. The same refusal appears when
the constructor sits in a match arm or an `if` branch of a generic function.

```miri
struct Walk<T>
    found T?
    remaining int

fn empty_walk(remaining int) Walk<int>
    Walk(None, remaining)

fn main()
    println(f"{empty_walk(3).remaining}")
```

`miri check` reports `Invalid return type: expected Walk<int>, got Walk<void>`
(MER_TYP_002) for the constructor call.
