# A panic message built with an f-string leaks when `assert_panics` catches it

`add` stops the program with a message that names the bad range,
`panic(f"range {start}..{end} is not within a list of {n} values")`, and a
test checks that with `assert_panics`. Every test passes, but under the heap
guard (`MIRI_HEAP_GUARD=1 miri test`) the test that catches the panics fails
with "leaked 3 allocations: ... (string, rc=1)", one formatted message per
caught panic. A panic with a plain string literal leaks nothing. A caught
panic should release its message, however it was built.

```miri
use system.testing.{assert_panics}

fn stop(n int)
    panic(f"bad {n}")

@test
fn probe()
    assert_panics(fn(): stop(1))
```
