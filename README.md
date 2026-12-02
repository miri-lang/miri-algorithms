# Miri Algorithms

[![CI](https://github.com/miri-lang/miri-algorithms/actions/workflows/ci.yml/badge.svg)](https://github.com/miri-lang/miri-algorithms/actions/workflows/ci.yml)

Classic algorithms and data structures written in [Miri](https://miri-lang.org),
each one beside the task it answers and the tests that pin its behaviour.

The repository has two jobs:

- **A corpus of real Miri programs.** Every algorithm is idiomatic, commented
  and tested, and is paired with a plain-language statement of the task, so it
  can be read as an example by a person and learned from by a model.
- **A test of the language.** The whole corpus is checked, formatted, run and
  run again under the heap guard against the newest commit of the
  [Miri compiler](https://github.com/miri-lang/miri), several times a day. A
  program the compiler cannot build or run correctly is kept, marked as
  blocked with a minimal repro, and comes back by itself when the compiler
  catches up.

[CATALOG.md](CATALOG.md) lists every algorithm with its cost and its status.

## Layout

```
algorithms/<topic>/<name>/
    task.md           the task, as it would be given to a programmer or a model
    <name>.mi         the solution, with a header comment on how it works and what it costs
    <name>_test.mi    its tests, run by `miri test`
    BLOCKED.md        only when the compiler cannot handle the program yet: the symptom and a repro
tools/corpus.py       the gate and the catalog generator
```

Each algorithm is self-contained: it uses the language and its standard
library and nothing else in this repository.

## Running it

Build the compiler from its `main` branch and put it on your `PATH`:

```bash
git clone https://github.com/miri-lang/miri.git
make -C miri install        # builds the compiler and its runtimes, links ~/.local/bin/miri
```

Then, in this repository:

```bash
miri test algorithms/sorting/merge_sort     # one algorithm's tests
python3 tools/corpus.py check               # the whole gate, as CI runs it
python3 tools/corpus.py check algorithms/sorting    # the gate for one topic
```

The gate takes the compiler from `--miri PATH`, then `$MIRI`, then `PATH`.

## The gate

For every algorithm the gate checks the layout, then runs `miri fmt --check`,
`miri check` (no errors, no warnings), `miri test --verify-mir`, and the tests
once more under `MIRI_HEAP_GUARD=1`, which catches leaks, double releases and
releases of memory the runtime never handed out.

- A **ready** algorithm passes every step.
- A **blocked** algorithm fails at least one compiler step, and its
  `BLOCKED.md` says why. Nothing in a blocked program is bent around the
  defect: it is written the way it should be written, and waits.
- When a blocked algorithm starts passing, the gate fails until its
  `BLOCKED.md` is deleted, so the list of blocked programs is never stale.

CI runs the gate on every push, on every pull request and on a schedule, each
time against the compiler's newest commit. A red scheduled run with no change
here means the compiler changed: either it fixed a blocked program or it broke
a ready one.

## Contributing

[AGENTS.md](AGENTS.md) is the guide for adding an algorithm. It is written for
coding agents and reads just as well for people.

## License

[MIT](LICENSE).
