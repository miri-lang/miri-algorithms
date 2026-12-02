# Agent Guide for Miri Algorithms

This repository is a library of classic algorithms and data structures written
in [Miri](https://miri-lang.org). You are adding to it as a careful author of
example code: every file here is read as a model of how Miri should be written.

## 1. What the repository is for

Keep both goals in mind for every decision:

1. **A real, large corpus of Miri programs.** Each program is idiomatic,
   commented, tested and paired with the task it answers. People read it as
   examples; models learn the language from it. Quality matters more than
   count, and variety matters more than repetition.
2. **A test of the language.** Algorithms combine collections, generics,
   recursion, closures and integer arithmetic in ways small test cases do not.
   A program the compiler refuses, miscompiles, leaks on or cannot format is a
   finding, and finding it is half the point. It is reported and kept, never
   worked around (§7).

## 2. Planning lives outside this repository

The list of algorithms to build, their order and every compiler defect found
here are kept in the maintainer's task tracker, not in this repository. There
is no roadmap, plan or TODO file here; do not create one.

1. **Find the task before you start**, and create one if there is none.
2. **Record what shipped on the task** in the same pass that lands the code:
   which algorithms are ready, which are blocked and on what.
3. **A discovery is a new task**: a compiler defect, a missing language
   feature, a gap in the standard library. Never only a note under another
   task, and never only a file in this repository.

Tracker ids, milestone names and planning vocabulary never appear in a tracked
file or a commit message.

## 3. What an algorithm is

One directory, `algorithms/<topic>/<name>/`, both names in `snake_case`,
holding exactly:

| File | What it is |
|---|---|
| `task.md` | The task as it would be given to a programmer or a model. |
| `<name>.mi` | The solution. |
| `<name>_test.mi` | Its tests. |
| `BLOCKED.md` | Only for a program the compiler cannot handle yet (§7). |

An algorithm is self-contained: it imports the standard library and its own
solution file, nothing else from this repository. A helper that is part of the
algorithm lives in the solution file. Related algorithms (merge sort and
bottom-up merge sort) are separate directories.

`CATALOG.md` is generated from the tree: run `python3 tools/corpus.py catalog`
after adding, renaming, blocking or unblocking an algorithm. Never edit it by
hand.

### 3.1 The task statement

`task.md` opens with `# Title` and then states the task in plain language:
what to write, the names and meaning of the functions or types, the behaviour
at the edges (empty input, duplicates, absent values, invalid arguments) and
the cost that is required. It describes the problem, not this solution: a
reader must be able to write the program from it without seeing the code.

### 3.2 The solution

```miri
// SPDX-License-Identifier: MIT

// Insertion sort. Grows a sorted prefix one element at a time: each new
// element is lifted out, the larger elements before it shift one slot to the
// right, and it drops into the gap they leave.
//
// Time: O(n^2) comparisons and moves; O(n) when the input is already sorted.
// Space: O(1) beyond the returned list.

use system.collections.list

/// Returns the elements of `items` in ascending order.
fn insertion_sort<T>(items [T]) [T]
    var sorted = items
    for i in 1..sorted.length()
        let key = sorted[i]
        var slot = i
        while slot > 0 and sorted[slot - 1] > key
            sorted[slot] = sorted[slot - 1]
            slot -= 1
        sorted[slot] = key
    sorted
```

- **The header** is the license line, a blank line, then a comment that names
  the algorithm, explains the idea a reader needs to follow the code, and
  states the cost on a `// Time:` line and a `// Space:` line.
- **A solution is a library.** No `main`, no printing, no `runtime`
  declarations, no `@test`.

### 3.3 The tests

`<name>_test.mi` opens with the license line, imports the solution with
`use local.<name>`, and holds `@test` functions only (plus helpers they share).

## 4. Writing Miri well

The code must be the Miri a fluent author would write: clean, minimal, and
obvious to read.

**Names**

- `snake_case` for functions, variables and files; `UpperCamelCase` for
  types; `SCREAMING_SNAKE_CASE` for constants.
- Name a thing for what it is, in full words: `frontier`, `crossed_out`,
  `remainder`. Loop indices (`i`, `j`) and the symbols the algorithm's own
  literature uses (`n`) are fine. No abbreviations, no type suffixes, no
  `tmp`, `data`, `result` or `helper`.
- A function is named for what it returns or does: `primes_up_to`,
  `shortest_distances`, `merge`.

**Shape**

- `let` by default; `var` only for what is written again.
- Functions take values and return values. A function that sorts returns the
  sorted list; the caller's argument is never changed. Collections are values
  in Miri, so `var sorted = items` is a cheap share that copies only when
  written.
- Make it generic when the algorithm does not depend on the element type
  (`fn merge_sort<T>(items [T]) [T]`), and concrete when it does.
- Absence is `T?`, never a sentinel such as `-1`. A failure the caller should
  handle is a `Result`.
- The last expression of a function is its value. Use `return` for a guard
  clause at the top, not at the end.
- Write types the short way in signatures: `[T]`, `{K: V}`, `{T}`, `T?`.
- Use the standard library for everything that is not the algorithm itself
  (a `Queue` in a breadth-first search, `min` and `max`), and never for the
  algorithm (no `.sort()` inside a sorting algorithm).
- Integer overflow stops the program. Use `wrapping_add`, `wrapping_mul` and
  `wrapping_sub` only where wrapping is part of the algorithm, such as a hash.
- Use a class instance through one name. Do not bind a second name to it and
  write through either one; state that must be reached from several places is
  kept in a collection and reached by index or key.
- No dead code, no commented-out code, no configuration flags, no options
  nobody uses.

**Comments**

- The header comment carries the idea and the cost (§3.2).
- Every function and type meant to be called from outside the file has a
  `///` comment stating its contract: what it returns, what it requires of its
  arguments, what it does at the edges.
- A comment inside a function explains why, where the reason is not obvious
  from the code: an invariant, a bound, a non-obvious starting point. It never
  restates the line below it.
- No banners, no decorations, no references to tasks, plans or other files'
  history.

**Layout**

`miri fmt` decides layout; the gate refuses a file that is not in its
canonical form. Run `miri fmt <file>` rather than formatting by hand.

**Looking things up**

Do not guess a name or a signature. Install the skill packs once with
`miri skill install` and read them; then ask the compiler:

```bash
miri view --type List --public                 # what can be called on a type
miri view system.math --outline --public       # what a module offers
miri explain MER_TYP_002                       # the rule behind a diagnostic
```

## 5. Writing tests

Tests are the specification of the algorithm, and they are what proves the
compiler ran it correctly. They must be comprehensive.

- **Cover the behaviour, not the lines**: the typical case; the empty input;
  a single element; duplicates; input already in order and in reverse;
  zero and negative numbers; the smallest and largest positions; a value that
  is absent; a second element type for a generic function (strings as well as
  integers); that the caller's argument is left as it was.
- **Check against an independent answer on a larger input**: published
  reference vectors where they exist, otherwise a brute-force oracle, the
  standard library, or an invariant the result must satisfy.
- **One behaviour per test, named as a sentence**:
  `duplicates_resolve_to_the_first_occurrence`, not `test_3`.
- **Deterministic**: no clock, no randomness, no files. Generate larger
  inputs with a few lines of arithmetic inside the test.
- **Every test can fail.** A test with no assertion, or one that would still
  pass with the algorithm broken, is not a test. `assert_eq(actual, expected)`
  in that order.
- At least five tests per algorithm; most need more. No `@ignore`, no
  `@xfail`: a test that cannot pass because of the compiler makes the
  algorithm blocked (§7).

## 6. The loop and the gate

```bash
miri check <name>.mi --format json     # errors and warnings, with repairs
miri fmt <name>.mi                     # canonical layout
miri test .                            # this algorithm's tests
python3 tools/corpus.py catalog        # refresh CATALOG.md
python3 tools/corpus.py check          # the whole gate, as CI runs it
```

The gate (`tools/corpus.py check`) checks the layout of every algorithm, then
runs `miri fmt --check`, `miri check` (no warnings allowed), `miri test
--verify-mir`, and the tests again under `MIRI_HEAP_GUARD=1`. It takes the
compiler from `--miri PATH`, then `$MIRI`, then `PATH`. Use a compiler built
from the newest commit of the compiler's `main` branch: CI does, and an older
compiler disagrees with it in both directions.

Work is done when the gate is green, the change is committed and pushed
(§8), CI is green, and the task tracker says what shipped.

## 7. When the compiler gets in the way

A program written the way it should be written may be refused, crash, hang,
leak, give a wrong answer, or be refused by `miri fmt`. That is a finding.

1. **Make sure it is the compiler.** Reduce the problem to a repro of a few
   lines that fails on its own, without the algorithm around it.
2. **Do not work around it.** Keep the program in its natural form. A blocked
   program is the idiomatic one, waiting; never a bent one, passing.
3. **Check the logic anyway.** In a scratch copy outside the repository, apply
   the smallest workaround and run the tests, so the committed program is
   expected to pass on the day the defect is fixed. The scratch copy is never
   committed.
4. **Add `BLOCKED.md`** beside the solution: a `# ` line naming the symptom
   in one sentence, a paragraph on what happens and what should (with the
   diagnostic code), and the minimal repro in a ```` ```miri ```` block. It
   describes the defect by its behaviour and names no tracker id.
5. **File the defect in the task tracker** with the repro, at once, before
   moving on to the next algorithm.
6. **Regenerate the catalog** and land the blocked algorithm like any other.

When the gate later reports a blocked algorithm as `UNBLOCKED`, the compiler
has caught up: delete its `BLOCKED.md`, regenerate the catalog, commit.

Two things are not a blocked program:

- **A missing language feature.** If the natural program needs something Miri
  does not have yet, the algorithm is not added; the tracker records that it
  waits on the feature.
- **Your own choice of design.** Preferring one natural form over another for
  the algorithm's sake is authorship. Changing form only because the compiler
  objected to the first one is a workaround.

## 8. Landing the work

1. The gate is green.
2. Stage exactly the files you touched, by name. Never `git add -A` or
   `git add .`.
3. Read `git diff --cached --stat` and account for every file.
4. Commit with this repository's style: an emoji and a conventional prefix
   on the subject, and a body that says why where the subject does not.
   `✨ feat: add Dijkstra's shortest paths`, `🚧 blocked: add red-black tree,
   waiting on the compiler`, `🔓 unblock: breadth-first search`,
   `🐛 fix:`, `📋 docs:`, `🔧 chore:`.
5. Push to `main`, then confirm the CI run for your commit is green.

Work lands on `main` directly; do not open pull requests unless asked.
`git stash` is not used in this repository. Land small batches: a handful of
algorithms of one topic per commit is easier to review than fifty.

## 9. Keep the repository clean

Everything tracked here is public the moment it is pushed.

- No tracker ids, milestone names or planning notes, in files or in commit
  messages.
- No agent transcripts, session logs or tool output.
- No absolute paths under a home directory, no machine or account details.
- No comparisons with other languages by name: say "elsewhere" where a
  comparison is needed.
- No generated files other than `CATALOG.md`.
