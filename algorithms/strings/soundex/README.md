# Soundex in Miri

Write `soundex(name)`, which returns the American Soundex code of a name, also
written as the Soundex code, a letter followed by three digits. Names that are
pronounced alike share a code: "Robert" and "Rupert" are both `R163`, and
"Ashcraft" and "Ashcroft" are both `A261`.

- The code starts with the first letter of the name, in capitals.
- Each later letter codes to a digit: 1 for B, F, P and V; 2 for C, G, J, K, Q,
  S, X and Z; 3 for D and T; 4 for L; 5 for M and N; 6 for R. A, E, I, O, U, Y
  and H and W have no digit.
- A letter whose digit is the same as the digit of the letter before it is
  left out. A vowel (A, E, I, O, U or Y) between two letters with the same
  digit lets both be written, so "Tymczak" is `T522`. H and W do not separate
  them, so "Ashcraft" is `A261`.
- The code is cut or padded with zeros to four characters: "Lee" is `L000`.
- Letters are compared without regard to case, and any character that is not
  an English letter from A to Z is ignored. Spaces, punctuation and accented
  letters do not count, so "O'Hara" is `O600` and "José" is `J200`.
- A name with no letters at all has no code: the result is absent.

The cost must be linear in the length of the name.

The published reference codes that the program must give are: Robert `R163`,
Rupert `R163`, Rubin `R150`, Ashcraft `A261`, Ashcroft `A261`, Tymczak `T522`,
Pfister `P236`, Honeyman `H555`, Lee `L000`, Gutierrez `G362` and Jackson
`J250`.

---

Solution: [`soundex.mi`](soundex.mi) · Tests: [`soundex_test.mi`](soundex_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
