# A variant with no payload cannot start a binding declared at a type parameter

`var tree Tree<T> = Tree.Empty`, inside a function generic over `T`, is refused with MER_TYP_002: "expected Tree<T>, got Tree<T>". The same declaration at a concrete type, `var tree Tree<int> = Tree.Empty`, is accepted.

`Tree.Empty` carries nothing that names the element type, so the declared type should name it, as it does at a concrete type, and as a parameter's type or a function's return type does for the same value inside the same generic function. The compiler should accept the declaration and build the empty tree at `Tree<T>`.

Minimal repro:

```miri
enum Slot<T>
    Empty
    Full(T)

fn filled<T>(item T) Slot<T>
    var slot Slot<T> = Slot.Empty
    slot = Slot.Full(item)
    slot

fn main()
    match filled(7)
        Slot.Full(value): println(f"{value}")
        Slot.Empty: println("empty")
```
