# ISBN validation in Miri

Write the check of ISBN book numbers: validate an ISBN-10 and an ISBN-13,
compute the check character of a payload, and convert an ISBN-10 to an ISBN-13.
An ISBN is the International Standard Book Number printed on the back of
books. Hyphens in an ISBN are ignored.

- An ISBN-10 has ten characters. The first nine are digits, weighted `10` down
  to `2`. The last is a digit or `X` (meaning `10`), weighted `1`. The weighted
  sum must be a multiple of `11`.
- An ISBN-13 has thirteen digits, weighted `1, 3, 1, 3, ...` from the left. The
  weighted sum must be a multiple of `10`.
- `isbn10_is_valid(isbn)` and `isbn13_is_valid(isbn)` return `Ok(true)` or
  `Ok(false)`. Any other problem is an error: a character that is not a digit,
  `X` or a hyphen (named with its position, counting characters from `1`), the
  wrong number of characters, or an `X` anywhere but the last place of an
  ISBN-10.
- `isbn10_check_character(payload)` returns the last character of an ISBN-10
  whose nine digits are `payload`: `"0"` to `"9"`, or `"X"`.
- `isbn13_check_digit(payload)` returns the last digit of an ISBN-13 whose first
  twelve digits are `payload`.
- `isbn10_to_isbn13(isbn)` converts a valid ISBN-10 to a thirteen-digit ISBN-13
  with no hyphens: the prefix `978`, the first nine digits of the ISBN-10, and a
  new check digit. It is an error if the ISBN-10 is not valid.

The results must match the published examples: `0-306-40615-2` is a valid
ISBN-10 and converts to `9780306406157`; `978-0-306-40615-7` is a valid
ISBN-13; `0-8044-2957-X` is a valid ISBN-10 whose check character is `X`.

---

Solution: [`isbn_validation.mi`](isbn_validation.mi) · Tests: [`isbn_validation_test.mi`](isbn_validation_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
