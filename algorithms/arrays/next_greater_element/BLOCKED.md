# A list literal that starts with `None` and holds a `Some` later is refused

The tests write the expected answers as a list literal, and when the first
element has no greater element after it that literal starts with `None`:
`List<int?>([None, Some(5), None])`. The type checker refuses it with
MER_TYP_039, "Array elements must have the same type: the first is `void?`,
but this one is `int?`", even though the element type is declared, and its
help, to declare the collection's element type, is what the code already
does. The literal should take its element type from the declaration, or
unify `None` with the `Some` that follows; `List([Some(5), None])`, with the
`Some` first, is accepted today.

```miri
use system.collections.list

fn main()
    let answers = List<int?>([None, Some(5)])
    let count = answers.length()
```
