# A `for` loop with an index over a list of tuples destructures each tuple

The tests walk the triples the solution returns with
`for triple, index in triples`, the loop that binds each element and its
position. Over a list of tuples the compiler instead reads the two names as
the parts of each tuple: for triples it refuses the loop with MER_TYP_058
("Destructuring mismatch: expected tuple of size 2"), and for pairs it binds
the wrong values and then stops with MER_CG_005, an internal codegen error.
The loop should bind the whole tuple to the first name and its index to the
second, as it does for a list of any other element type; a tuple is
destructured only when the names are written in parentheses.

```miri
use system.collections.list

fn main()
    let triples = List([(1, 2, 3), (4, 5, 6)])
    for triple, index in triples
        let first = triple.0 + index
```
