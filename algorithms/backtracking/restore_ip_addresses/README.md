# Restore IP addresses in Miri

Write `restore_ip_addresses(digits)`, which finds every IPv4 address a string
of digits could be once the dots are put back between them.

- An address is four parts joined by dots, `"192.168.0.1"`. Each part is a
  number from 0 to 255, written in the decimal digits 0 to 9 without leading
  zeros: `"0"` is a part, `"01"` and `"256"` are not.
- Return every address that uses all the characters of `digits`, in their
  order, with three dots put between them. List them in lexicographic order
  of their parts' lengths, a shorter first part first:
  `restore_ip_addresses("25525511135")` is
  `["255.255.11.135", "255.255.111.35"]`.
- A string that cannot be cut into four such parts has no address: one
  shorter than 4 or longer than 12 characters, or one holding any character
  other than the digits 0 to 9 (a sign, a dot, a digit of another script).
- Search by backtracking, cutting one part of one to three digits at a time,
  and stop as soon as a part is refused or the digits left could not fill
  the parts left.

---

Solution: [`restore_ip_addresses.mi`](restore_ip_addresses.mi) · Tests: [`restore_ip_addresses_test.mi`](restore_ip_addresses_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
