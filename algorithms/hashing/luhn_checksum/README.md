# Luhn checksum in Miri

Write the Luhn checksum, the mod 10 check that ends payment card numbers, IMEI
numbers and many other identifiers. It is also called the Luhn algorithm or
the mod 10 algorithm. It catches every single-digit error and every swap of two
adjacent digits, except the swap of 0 and 9.

- `luhn_is_valid(number)` returns `Ok(true)` when the digits of `number` pass
  the check and `Ok(false)` when they do not. Counting from the rightmost digit,
  every second digit is doubled, and a doubled digit above `9` has `9` taken
  away. The number is valid when the total is a multiple of `10`.
- `luhn_check_digit(payload)` returns the digit, from `0` to `9`, that appended
  to `payload` makes the number valid.
- Spaces may separate the digits and are skipped. Any other character that is
  not a digit is an error that names the character and its position, counting
  characters from `1`. Text with no digits is an error.

The reference number `79927398713` is valid, and its payload `7992739871` has
the check digit `3`. The published test card numbers `4111111111111111`,
`5555555555554444`, `378282246310005` and `6011111111111117` are all valid.

---

Solution: [`luhn_checksum.mi`](luhn_checksum.mi) · Tests: [`luhn_checksum_test.mi`](luhn_checksum_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
