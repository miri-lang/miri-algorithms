# Turing machine in Miri

A Turing machine, introduced by Alan Turing in 1936, is the simplest model of a
general-purpose computer: a head that reads and writes symbols on an unbounded
tape, a finite set of states, and a table of rules. In its current state,
reading the symbol under the head, a rule says which symbol to write, whether
to move the head left, right or not at all, and which state to enter next. This
program runs a deterministic machine of that kind. Write it for the Miri
programming language, a statically typed, natively compiled programming language
with first-class GPU programming.

A machine is a `Machine`: a table of rules, keyed by the pair (state, symbol
read) and giving an `Action`, together with the start state and the halting
state. The symbol 0 is blank, and the tape is blank everywhere it has not been
written. The tape is unbounded in both directions, so the head can always move
on. The program provides:

- `tape_from(symbols, head)`, which builds a tape holding `symbols` with the head
  on one of them. It returns `Result.Err` when `head` is not an index of
  `symbols`.
- `blank_tape()`, which is a tape with no symbols written.
- `run(machine, tape, step_limit)`, which runs the machine from its start state
  until it enters the halting state. It returns the number of steps and the tape
  left behind. The step that enters the halting state counts. The run returns
  `Result.Err` when the machine has no rule for its state and symbol, when it has
  taken `step_limit` steps without halting, or when `step_limit` is negative.
- `cells(tape)` and `count_symbol(tape, symbol)`, which read the tape back: the
  cells from the leftmost to the rightmost the head has reached, and how many of
  them hold a symbol.

The tape is kept as two stacks, one for the cells to the left of the head and
one for the cells to its right, each with the nearest cell on top. A move hands
the cell it leaves to the other stack and takes the next cell from its own, so
every step costs the same wherever the head is. A run that moves onto a cell
the tape has never held sees a blank there. The tape passed in is never changed.

As checks, the program runs an increment in binary, which adds one to a number
written on the tape, and two busy beavers. A busy beaver is a halting machine of
its size that leaves as many ones on the tape as it can. The two-state one halts
after 6 steps with 4 ones on the tape, the most any two-state machine leaves.
The three-state one here halts after 13 steps with 6 ones, the most any
three-state machine leaves, and the step count follows the convention that the
step entering the halting state counts.

The cost is O(1) for each step, so a run of `s` steps costs O(s) time, and it
uses O(s) space for the cells the head has visited.

---

Solution: [`turing_machine.mi`](turing_machine.mi) · Tests: [`turing_machine_test.mi`](turing_machine_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
