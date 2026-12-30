# A device buffer with the size of a generic parameter cannot be created

The program needs fresh device buffers as long as its input, for the parities,
the ranks and the separators, and the compiler
refuses `Array<T, Size>()` inside a function generic over `Size` with
MER_TYP_052 ("requires a compile-time constant size"). It should accept it: the
size is a value parameter, fixed at every call, so each call creates an array of
exactly that size, as a literal size does. Without it the program has no buffer
to write to.

The host refuses the same declaration, so the minimal repro needs no device. It
should print 6:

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
