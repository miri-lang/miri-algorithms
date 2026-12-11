# Reading an element back into the variable that indexes it fails the bounds check

`border = failure[border]` stops the program with an out-of-bounds error
whenever the element read is not itself a valid index of the list: a negative
element, or one past the end. The error reports that element's value as the
index, so the check runs after the store, against the variable's new value.
When the element happens to be a valid index the assignment works. Reading
the element into a new variable first works too. The assignment should read
`failure[border]` with the old value of `border`, check that index once, and
store the element: here Booth's algorithm follows its failure function, whose
entries start at -1.

```miri
use system.collections.list

fn main() int
    let failure = List([-1, 0, 0])
    var border = 0
    border = failure[border]
    println(f"{border}")
    0
```

The program should print `-1`. It stops with the runtime error
`Array index out of bounds: the len is 3 but the index is -1` instead.
