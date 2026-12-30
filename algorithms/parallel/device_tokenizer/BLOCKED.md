# A device buffer of tables cannot be created: not at a generic size, and not with a field that is an enum

Two defects stand in the way.

The program needs fresh device buffers as long as its input, and the compiler
refuses `Array<T, Size>()` inside a function generic over `Size` with
MER_TYP_052 ("requires a compile-time constant size"). It should accept it: the
size is a value parameter, fixed at every call. The host refuses the same
declaration, so the repro needs no device. It should print 6:

```miri
use system.collections.array

fn doubled<Size>(values Array<int, Size>) Array<int, Size>
    var target = Array<int, Size>()
    for i in 0..Size
        target[i] = values[i] * 2
    target

fn main()
    let values Array<int, 3> = [1, 2, 3]
    println(f"{doubled(values)[2]}")
```

The elements of three of the buffers are structs with a field that is an enum
without payloads, and `Array<T, N>()` is refused for such a struct, also with
MER_TYP_052: "allocates its elements zeroed, which is not a valid" value. It is
one: the variants of an enum without payloads are numbered from 0, so an element
of zeros holds the first variant. This repro should print 0:

```miri
use system.collections.array

enum State
    Code
    Text

struct Cell
    state State

fn main()
    let cells = Array<Cell, 4>()
    println(f"{cells[3].state as int}")
```
