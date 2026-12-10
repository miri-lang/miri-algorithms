# A list of a recursive enum's values crashes the compiler once it is instantiated

The iterative traversals keep their stack of subtrees in a list of the tree
type. The solution on its own passes `miri check`, but as soon as a test uses
one of its generic functions at a concrete type, the compiler stops with a
stack overflow ("thread has overflowed its stack", then "fatal runtime error:
stack overflow, aborting") before any diagnostic is printed. The same happens
for the minimal program below, where the list is never even pushed to. The
program should be checked and run like any other: the stack of subtrees is a
list of the tree values, as written.

```miri
use system.collections.list

enum Tree
    Empty
    Node(Tree, int, Tree)

fn main() int
    var pending = List<Tree>()
    0
```
