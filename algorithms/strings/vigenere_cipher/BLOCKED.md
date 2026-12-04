# `Result.Err(..)` beside a value of a known `Result` type is refused in a generic call

The tests compare a refused key's result with
`assert_eq(vigenere_encrypt("text", ""), Result.Err("the key is empty"))`.
`miri check` refuses every such line with MER_TYP_002, "Type mismatch for
argument 'expected': expected Result<String, String>, got Result<T, String>":
the success type of `Result.Err(..)` is left open instead of being taken from
the other argument, whose type is known. `Result.Ok(..)` in the same place is
accepted, and so is `Result.Err(..)` passed where a concrete `Result` type is
declared. The call should check, `T` taking the type of the other argument.

```miri
fn same<T>(a T, b T) bool
    a == b

fn main()
    let r Result<int, String> = Result.Ok(1)
    let equal = same(r, Result.Err("x"))
    let swapped = same(Result.Err("x"), r)
    let checks = equal or swapped
```
