# Ten-pin bowling score in Miri

Score a game of ten-pin bowling from its rolls. Each roll is the number of pins
it knocked down, in the order the rolls were made. Write
`bowling_score(rolls)` in the Miri programming language. It returns
`Result.Ok` with the score of the game, or `Result.Err` with a message
naming the fault when the rolls are not a full game.

A game has ten frames. In frames 1 to 9 a bowler rolls once or twice, and in
frame 10 up to three times.

- A strike is ten pins with the first roll. It ends the frame at once and is
  worth ten plus the next two rolls.
- A spare is ten pins across two rolls. It is worth ten plus the next roll.
- Any other frame is worth the pins it knocked down.
- The tenth frame's bonus rolls count once, as its own pins. After a strike in
  the tenth frame the pins are reset, so the next two rolls are scored as a
  fresh rack.

The score is the total over the ten frames. For example the rolls 1, 4, 4, 5,
6, 4, 5, 5, 10, 0, 1, 7, 3, 6, 4, 10, 2, 8, 6 score 133. A perfect game is
twelve strikes and scores 300.

The rolls are refused, with an error, when:

- a roll is outside 0 to 10 pins, the message naming the roll;
- a frame knocks down more than ten pins, or the last two rolls of the tenth
  frame do so after a strike, the message naming the frame;
- the rolls end before a frame is finished, the message naming that frame;
- rolls follow the tenth frame, which ends the game.

`rolls` is not changed. The cost is O(n) for n rolls.

---

Solution: [`bowling_score.mi`](bowling_score.mi) · Tests: [`bowling_score_test.mi`](bowling_score_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
