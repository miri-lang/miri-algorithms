# A device buffer sized by a value parameter cannot be created

The generic function declares its atomic counter buffer with `Array<Atomic<i32>, Bins>()`, where `Bins` is a value parameter, and the compiler refuses it with MER_TYP_052. The same declaration with a literal size is accepted.

A generic function that needs a fresh array of a size given by a value parameter is refused in the same way on the host. The compiler should accept the declaration: the size is known at each call, and the program creates an array of exactly that size, as it does for a literal. The refusal leaves the counter buffer, and so the whole histogram, unwritable in its natural form.

Minimal repro, on the host (the same refusal applies to `gpu var` declarations):

```miri
use system.collections.array

fn doubled<Size>(values Array<int, Size>) Array<int, Size>
    var target = Array<int, Size>()
    for i in 0..Size
        target[i] = values[i] * 2
    target

fn main()
    let values Array<int, 3> = [1, 2, 3]
    let doubled_values = doubled<3>(values)
    println(f"{doubled_values[2]}")
```
