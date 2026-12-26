# Stack machine in Miri

A stack machine runs a program of simple instructions that act on a stack of
values, the way a virtual machine or a bytecode interpreter does. This one is
written in the Miri programming language, a statically typed, natively compiled
programming language with first-class GPU programming, and it works on whole
numbers.

Write an interpreter for the instructions below. A program is a list of
instructions, run from the first one. The stack starts empty and the output
starts empty.

- `Push(n)` pushes the number `n`.
- `Pop` removes the top value. `Duplicate` copies the top value. `Swap`
  exchanges the two top values. `Over` copies the second value to the top.
- `Add`, `Subtract`, `Multiply` and `Divide` take the two top values, with the
  lower one as the left operand, and push the result. Division truncates toward
  zero, so `-7 / 2` is -3.
- `Output` writes the top value to the output without removing it.
- `Jump(i)` continues at instruction `i`. `JumpIfZero(i)` pops the top value
  and continues at instruction `i` when it is zero, and at the next instruction
  otherwise.
- `Halt` stops the program. Running past the last instruction also stops it, and
  so does a jump to the position just past the last instruction.

`run(program, step_limit)` returns the output as a result. It is an error when
the program executes more than `step_limit` instructions without stopping, when
an instruction finds too few values on the stack, when a division has a divisor
of 0, or when a jump names a position outside the program. Each error names the
instruction where it happened, counting from 0, except the step limit, which
names the limit.

The program passed in is not changed. Each instruction takes constant time, and
the stack and the output are the only other memory the interpreter keeps.

---

Solution: [`stack_machine.mi`](stack_machine.mi) · Tests: [`stack_machine_test.mi`](stack_machine_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
