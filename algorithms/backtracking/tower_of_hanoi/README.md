# Tower of Hanoi in Miri

Write `tower_of_hanoi(disks)`, which returns the moves that solve the Tower of
Hanoi puzzle, also called the Tower of Brahma. Three pegs are numbered 0, 1
and 2; a tower of disks, numbered from 1 for the smallest, starts on peg 0
with the largest at the bottom. The tower must end on peg 2. A move lifts the
top disk of one peg and places it on another, and a disk may never be placed
on a smaller one.

- Define a `Move` holding the `disk` moved, the `source` peg it leaves and the
  `target` peg it is placed on.
- Return the shortest solution, 2^n - 1 moves for n disks, in the order they
  are made: the one that first moves the n - 1 smaller disks to peg 1, then
  disk n to peg 2, then the smaller disks onto it. For two disks it is disk 1
  from 0 to 1, disk 2 from 0 to 2, disk 1 from 1 to 2.
- A tower of zero disks, or a negative count, needs no moves.
- Cost: O(2^n) time, and recursion no deeper than n.

---

Solution: [`tower_of_hanoi.mi`](tower_of_hanoi.mi) · Tests: [`tower_of_hanoi_test.mi`](tower_of_hanoi_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
