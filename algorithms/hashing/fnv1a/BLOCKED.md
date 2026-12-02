# `miri fmt` refuses a hexadecimal literal above the signed 64-bit range

The program compiles and every test passes, but `miri fmt` cannot render a
hexadecimal literal whose value needs the top bit of a `u64`: it stops with
`MER_BLD_019` ("formatting would drop the comment `0x8000000000000000`") and
leaves the file as it was. The tests state the published FNV-1a reference
vectors in hexadecimal, as every reference does, so the test file cannot be
checked against the canonical form. The same value written in decimal, and a
hexadecimal literal up to `0x7fffffffffffffff`, are formatted.

## Minimal repro

```miri
fn top_bit() u64
    0x8000000000000000
```

`miri check` accepts the file; `miri fmt --check` fails.
