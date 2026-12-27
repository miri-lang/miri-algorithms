# A device array cannot be created with the size of a generic parameter

The natural program allocates the output rank array with the size of the
vertex count, a value parameter, and the compiler refuses it with MER_TYP_052,
although the size is known at every call.

`Array<T, Size>()` inside a function generic over `Size` is refused with
MER_TYP_052 ("requires a compile-time constant size"). The compiler should accept
it: the size is a value parameter, fixed for each call, so the array can be
allocated on the device for that call. Without it, the one output buffer of a
double-buffered step cannot be written in its natural form, and the program
cannot be built.

The minimal repro:

```miri
use system.collections.array

fn fresh<Size>() Array<f32, Size>
    gpu var target = Array<f32, Size>()
    let result = target
    result
```
