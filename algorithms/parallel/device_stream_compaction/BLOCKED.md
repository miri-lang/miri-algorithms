# A generic-sized device buffer cannot be created, and a kernel cannot call a function it is given

Two defects stand in the way.

The program needs fresh device buffers as long as its input, for the ranks and
for the output, and the compiler refuses `Array<T, Size>()` inside a function
generic over `Size` with MER_TYP_052 ("requires a compile-time constant size").
It should accept it: the size is a value parameter, fixed at every call. The host
refuses the same declaration, so the repro needs no device. It should print 6:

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

The program also calls the predicate it is given inside a kernel. The compiler
accepts the call, and the kernel then fails when it is launched, with a shader
error (MER_RT_013). The kernel should run the function it was given, or the
compiler should refuse the call. This repro should print 1:

```miri
use system.collections.array

fn marked(values Array<i32, 2>, keep fn(i32) bool) Array<i32, 2>
    gpu var marks = values
    gpu forall i in 0..2
        marks[i] = 1 if keep(marks[i]) else 0
    let host = marks
    host

fn main()
    let values Array<i32, 2> = [3, 8]
    println(f"{marked(values, fn(value i32) bool: value > 5)[1]}")
```
