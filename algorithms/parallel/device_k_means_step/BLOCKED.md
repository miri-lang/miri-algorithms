# A device array cannot be created with the size of a generic parameter

The natural program allocates the array that records each point's nearest
centre with the number of points, a value parameter, and the compiler refuses it
with MER_TYP_052, although the size is known at every call.

`Array<T, Size>()` inside a function generic over `Size` is refused with
MER_TYP_052 ("requires a compile-time constant size"). The compiler should accept
it: the size is a value parameter, fixed for each call, so the array can be
allocated on the device for that call. Without it, the assignment launch cannot
write its result to a buffer of its own, and the program cannot be built.

The minimal repro:

```miri
use system.collections.array

fn fresh<Size>() Array<f32, Size>
    gpu var target = Array<f32, Size>()
    let result = target
    result
```
