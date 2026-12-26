# Mastermind scoring in Miri

Mastermind is a code-breaking game. One player hides a code of coloured pegs and
the other guesses it, and after each guess the hider marks the guess with black
and white pegs. Write `score(secret, guess)` for the Miri programming language, a
statically typed, natively compiled programming language with first-class GPU
programming, to compute those marks. The marks are also called the black-peg and
white-peg scoring of Mastermind.

A code and a guess are lists of colours, each colour an `int`. The two lists
have the same length, and a colour may repeat within either list. A black peg is
a position where the guess and the code have the same colour. A white peg is a
peg of the guess with a colour that the code has somewhere else, and each peg of
the code can be matched at most once. So a code with two reds and a guess with
three reds scores at most two pegs for red.

The function returns `Result.Ok` with a `Score` that holds the number of black
pegs and the number of white pegs. It returns `Result.Err` with a message that
gives both lengths when the code and the guess differ in length. Codes of length
zero score nothing. Neither list is changed.

The cost is O(n) time for codes of length n, and O(n) space for the counts of
the colours used.

---

Solution: [`mastermind_scoring.mi`](mastermind_scoring.mi) · Tests: [`mastermind_scoring_test.mi`](mastermind_scoring_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
