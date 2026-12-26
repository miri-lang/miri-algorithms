# Finite state machine in Miri

A finite state machine is a model of anything that is always in one of a fixed
set of states and changes state when an event arrives, possibly producing an
output on the way. Traffic lights, lexers, network protocols and the
coin-operated machines on station platforms are all written this way. This
program is a vending machine, the classic example: it is either idle, or holds
some credit that the customer has put in, and events are coins, a product
selection and a cancellation. Write the machine for the Miri programming
language, a statically typed, natively compiled programming language with
first-class GPU programming.

The states are `Idle`, with nothing inserted, and `Credit(cents)`, with the
money inserted so far. The events are `Coin(cents)`, `Select(product)` and
`Cancel`. The machine sells three products, and money is in cents:

| Product   | Price |
|-----------|-------|
| Water     | 65    |
| Chips     | 85    |
| Chocolate | 120   |

The machine accepts coins of 5, 10, 25 and 100 cents, and holds at most 500
cents at once. The transition function, `transition(state, event)`, returns
`Result.Ok` with an `Outcome`: the next state, the product dispensed if any, and
the change in cents. A cancellation returns the whole credit as change. An
event the state does not accept returns `Result.Err` with a message saying what
is wrong. These are the refusals:

- a coin that is not a valid denomination, or that would take the credit past
  500 cents;
- a selection with nothing inserted, or with less credit than the price;
- a cancellation with nothing inserted.

A refused event leaves the state the caller holds unchanged, so the customer can
insert more money and select again. The machine holds no state of its own: the
caller keeps the current state and passes it to each event.

The cost is O(1) for each event, and O(1) space.

---

Solution: [`finite_state_machine.mi`](finite_state_machine.mi) · Tests: [`finite_state_machine_test.mi`](finite_state_machine_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
