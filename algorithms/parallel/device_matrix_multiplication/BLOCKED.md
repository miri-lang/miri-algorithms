# A device buffer sized by a product of value parameters cannot be created

The generic function creates its product buffer with `Array<f32, Rows * Columns>()`, where the size is an expression over value parameters, and the compiler refuses it with MER_TYP_052. The same declaration with a literal size is accepted, and the kernel itself runs correctly with one.

A generic function that needs a fresh array whose size is an expression over value parameters is refused in the same way on the host. The compiler should accept the declaration: each call fixes the size, and the program creates an array of exactly that many elements, as it does for a literal. Until it does, the product, and so the whole matrix multiplication, has no natural form.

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
