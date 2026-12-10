# A list, array or map whose elements are a recursive enum crashes the compiler

A program that uses a collection of a recursive enum (a `List<Tree>`, an
array literal of `Tree` values, a `Map<K, Tree>`, a `[Tree]` parameter, or a
list of structs that hold a `Tree`) stops `miri check` itself with a stack
overflow ("thread has overflowed its stack", then "fatal runtime error: stack
overflow, aborting"), before any diagnostic is printed. The enum needs only
one variant that holds itself, generic or not. A `[Tree]` field that no code
reads, a list of class instances that hold a `Tree`, and an optional `Tree?`
are accepted. The program should be checked like any other: here the heap of
partial code trees is a list of `Tree` values.

```miri
enum Tree
    Leaf
    Node(Tree)

fn main()
    let trees = [Tree.Leaf]
```
