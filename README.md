# Miri Algorithms

**Classic algorithms and data structures in the Miri programming language.**

[![CI](https://github.com/miri-lang/miri-algorithms/actions/workflows/ci.yml/badge.svg)](https://github.com/miri-lang/miri-algorithms/actions/workflows/ci.yml)

The [Miri programming language](https://miri-lang.org) is a general-purpose
compiled language with GPU programming built in. This repository is a library
of algorithms written in Miri: sorting, searching, graphs, dynamic
programming, trees, hashing, number theory and more. Each one comes with a
plain-language statement of the problem, an idiomatic and commented solution,
and a thorough set of tests.

Use it to see what Miri code looks like, to learn the Miri language by
example, or to start from an implementation that is already tested.

## What Miri code looks like

Insertion sort, generic over any element that can be compared:

```miri
use system.collections.list

/// Returns the elements of `items` in ascending order.
fn insertion_sort<T>(items [T]) [T]
    var sorted = items
    for i in 0..sorted.length()
        let key = sorted[i]
        var slot = i
        while slot > 0 and sorted[slot - 1] > key
            sorted[slot] = sorted[slot - 1]
            slot -= 1
        sorted[slot] = key
    sorted
```

Collections are values in Miri. `var sorted = items` shares the caller's list
and copies it only when it is first written, so the function hands back a
sorted list and the caller's list stays as it was. There are no ownership
annotations to write and no garbage collector underneath.

And a test for it, run by `miri test`:

```miri
use system.collections.list
use system.testing.{assert_eq}
use local.insertion_sort

@test
fn duplicates_are_kept()
    assert_eq(insertion_sort(List([3, 1, 3, 2, 1])), List([1, 1, 2, 3, 3]))
```

## What is in the library

[CATALOG.md](CATALOG.md) lists every algorithm with its running time, its
memory use and its tests. The library is organised by topic:

| Topic | Examples |
|---|---|
| [Sorting](algorithms/sorting) | insertion sort, merge sort, radix sort, bitonic sorting network |
| [Searching](algorithms/searching) | binary search, lower bound |
| [Arrays](algorithms/arrays) | two sum, maximum subarray, merge intervals |
| [Strings](algorithms/strings) | Knuth–Morris–Pratt search, suffix array, Burrows–Wheeler transform |
| [Graphs](algorithms/graphs) | breadth-first search, Dijkstra's shortest paths, maximum flow |
| [Dynamic programming](algorithms/dynamic_programming) | edit distance, travelling salesman (Held–Karp), convex hull trick |
| [Trees](algorithms/trees) | binary search tree, AVL and red-black trees, trie |
| [Data structures](algorithms/data_structures) | binary heap, priority queue |
| [Range queries](algorithms/range_queries) | Fenwick tree, segment tree with lazy propagation, union-find |
| [Linked structures](algorithms/linked_structures) | doubly linked list, red-black tree with deletion, B-tree, dancing links |
| [Greedy algorithms](algorithms/greedy) | activity selection, fractional knapsack, task scheduler |
| [Backtracking](algorithms/backtracking) | permutations, N-queens, sudoku solver |
| [Hashing](algorithms/hashing) | FNV-1a, Adler-32, Bloom filter, LZW compression |
| [Mathematics](algorithms/math) | greatest common divisor, sieve of Eratosthenes, big integers |
| [Numerical methods](algorithms/numerical) | Newton's method, Simpson's rule, fast Fourier transform |
| [Combinatorics](algorithms/combinatorics) | Catalan numbers, integer partitions, Gray code |
| [Bit manipulation](algorithms/bit_manipulation) | population count, single number by exclusive or, power of two |
| [Geometry](algorithms/geometry) | convex hull, point in polygon, closest pair of points |
| [Matrices](algorithms/matrices) | Strassen multiplication, spiral order, maximal rectangle |
| [Simulations and interpreters](algorithms/simulation) | Game of Life, expression parser, stack machine, Turing machine |
| [Parallel algorithms](algorithms/parallel) | parallel prefix sum, Jacobi iteration, bitonic sorting network |

Every algorithm lives in its own directory:

```
algorithms/<topic>/<name>/
    README.md         the problem, in plain language
    <name>.mi         the solution in Miri, with a comment on how it works and what it costs
    <name>_test.mi    its tests
```

Each one is self-contained: it uses the Miri language and its standard
library, and nothing else in this repository.

## Running the algorithms

Install Miri by building the compiler from its `main` branch:

```bash
git clone https://github.com/miri-lang/miri.git
make -C miri install        # builds the compiler and links ~/.local/bin/miri
```

Then, in this repository:

```bash
miri test algorithms/sorting/merge_sort     # run one algorithm's tests
python3 tools/library.py check               # the full check, as CI runs it
```

## How the library is kept correct

Every algorithm is formatted with `miri fmt`, checked with `miri check` with
no warnings allowed, and tested with `miri test`, once normally and once
under the heap guard, which catches leaks and double releases. CI does this on
every change and several times a day, always against the newest commit of the
[Miri compiler](https://github.com/miri-lang/miri) rather than a release, so
the library always matches the language as it is today. Programs that run on
the GPU are checked on every change too, and their tests run nightly on a
machine with a GPU.

Miri is a young language, and now and then a program written the natural way
runs ahead of the compiler. Such a program is kept exactly as it should be
written and marked as waiting, with a `BLOCKED.md` beside it that gives a
minimal repro. The check notices the day the compiler catches up, and the
program rejoins the library.

## Contributing

New algorithms, more tests and clearer explanations are welcome.
[AGENTS.md](AGENTS.md) is the guide: it is written for coding agents and reads
just as well for people.

## About Miri

- Website and documentation: [miri-lang.org](https://miri-lang.org)
- The Miri compiler: [github.com/miri-lang/miri](https://github.com/miri-lang/miri)
- Writing Miri with a coding agent: [Miri for agents](https://miri-lang.org/docs/agents/)

Elsewhere the Miri programming language is tagged `mirilang`.

## License

[MIT](LICENSE).
