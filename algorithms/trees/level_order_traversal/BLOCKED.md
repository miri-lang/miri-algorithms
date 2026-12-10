# A queue of a recursive enum's values crashes the compiler

The level-order traversal keeps the subtrees still to visit in a queue of the
tree type. Checking the program stops with a stack overflow ("thread has
overflowed its stack", then "fatal runtime error: stack overflow, aborting")
before any diagnostic is printed; the test file that uses the traversal at a
concrete type fails the same way. A queue of the tree values should be checked
and run like any other collection of them.

```miri
use system.collections.queue

enum Tree
    Empty
    Node(Tree, int, Tree)

fn main() int
    var queue = Queue<Tree>()
    0
```
