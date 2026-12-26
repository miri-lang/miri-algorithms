# Reverse Polish calculator in Miri

A reverse Polish calculator, also called postfix evaluation, reads an
arithmetic expression in which each operator comes after its operands, as
`3 4 +` for 3 plus 4. The expression needs no parentheses, and one stack is
enough to evaluate it. This version is written in the Miri programming language,
a statically typed, natively compiled programming language with first-class GPU
programming.

Write `evaluate_rpn(expression)`, which takes a string of words separated by
spaces and returns the value as a result. Each word is either a whole number,
such as `7` or `-3`, or one of the operators:

- `+`, `-` and `*` add, subtract and multiply.
- `/` divides and truncates toward zero, so `7 2 /` is 3 and `-7 2 /` is -3.
- `^` raises the word before it to the power of the word after it, so
  `2 10 ^` is 1024. The exponent must not be negative, and `0 0 ^` is 1.

An operator takes its two operands from the stack: the value pushed first is
the left operand. The expression `5 1 2 + 4 * + 3 -` is 14. Extra spaces between
words are ignored.

The result is an error, naming the word and its position counting from 0, when:

- a word is neither a whole number nor an operator, as in `unknown token 'x'`;
- an operator has fewer than two values before it;
- a division has a divisor of 0, or a power has a negative exponent;
- the expression leaves more or fewer than one value at the end, or has no
  words at all.

The expression passed in is not changed. Evaluation takes time proportional to
the number of words, and the stack is the only other memory it needs.

---

Solution: [`reverse_polish_calculator.mi`](reverse_polish_calculator.mi) · Tests: [`reverse_polish_calculator_test.mi`](reverse_polish_calculator_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
