# Object pool in Miri

An object pool keeps a fixed number of reusable places for objects. A caller
takes a place with `acquire`, uses the object it gets back through a handle,
and gives the place back with `release`, which returns the object too. Pools
bound the memory a program may use at once and make the cost of a reused
object a lookup rather than a new allocation. Write `ObjectPool<T>`, a pool of
values of any type, with these operations:

- `ObjectPool(capacity)` creates an empty pool that holds at most `capacity`
  objects at once; a capacity below one stops the program.
- `acquire(value)` stores the value in a free place and returns a handle to
  it. When every place is in use, it returns the error `PoolError.Exhausted`
  and stores nothing.
- `release(handle)` takes the object out of the pool, frees its place for a
  later `acquire`, and returns the object. It returns `None` when the handle
  is stale.
- `get(handle)` returns the object the handle names, or `None` when the handle
  is stale. `set(handle, value)` replaces that object and answers `true`, or
  answers `false` and changes nothing when the handle is stale.
- `contains(handle)` answers whether the handle names an object in use.
- `in_use()` reports how many objects are in use, and `capacity()` how many
  the pool holds at most.

A handle names its object only until the object is released. After that the
handle is stale, even when a later `acquire` takes the same place: a stale
handle never reaches the new object, and releasing it again does nothing. Two
objects in use have two different handles.

`acquire`, `release`, `get`, `set` and `contains` each take constant time.

---

Solution: [`object_pool.mi`](object_pool.mi) · Tests: [`object_pool_test.mi`](object_pool_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
