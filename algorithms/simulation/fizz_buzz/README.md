# FizzBuzz in Miri

FizzBuzz, also called Fizz buzz, is the counting exercise that says a word in
place of a number when a rule applies. Write it in the Miri programming
language, a statically typed, natively compiled programming language with
first-class GPU programming.

- `fizz_buzz(count)` returns the lines for the numbers 1 to `count`, in order.
  A number that is a multiple of 3 is the word `Fizz`, a multiple of 5 is
  `Buzz`, and a multiple of both, 15, is `FizzBuzz`. Any other number is its
  own decimal text, so the first line is `1` and the fifteenth is `FizzBuzz`.
  When `count` is less than 1 the result is an empty list.
- `fizz_buzz_with(count, rules)` does the same for any set of rules. A rule is
  a divisor and a word. For each number, the words of the rules that divide it
  are joined in the order the rules are given, so with the rules
  `(5, "Buzz")` and `(3, "Fizz")` the number 15 is `BuzzFizz`. A number that
  no rule divides is its own text, and an empty list of rules says every
  number as itself. A rule whose divisor is less than 1 is an error that names
  the word of that rule. Otherwise the result holds the lines.

The rules passed in are not changed. The work takes time proportional to the
number of lines times the number of rules, and the lines are the only memory
it needs beyond the rules.

---

Solution: [`fizz_buzz.mi`](fizz_buzz.mi) · Tests: [`fizz_buzz_test.mi`](fizz_buzz_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
