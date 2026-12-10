# Network delay time in Miri

A signal is sent from one node of a network, and each node passes it on at once
along its outgoing links. The network delay time is how long the signal takes
to reach every node: the time at which the last node hears it. It is a classic
shortest-path problem, where the answer is the largest of the shortest times
from the sending node.

The network is given as a list of links, each a triple `(from, to, time)`
meaning that the signal crosses that link from `from` to `to` in `time`. The
nodes are numbered `0` to `node_count - 1`. A link's time is zero or more.
Links may repeat, may join a node to itself, and may run one way only.

Write `network_delay_time(times, node_count, source)`. It returns the delay as
an optional integer.

- The delay is the time at which the last node hears the signal, counting from
  the moment it leaves `source`. The source hears it at time `0`, so a network
  of one node has delay `0`.
- It returns `None` when some node is never reached, because no path of links
  carries the signal to it.

---

Solution: [`network_delay_time.mi`](network_delay_time.mi) · Tests: [`network_delay_time_test.mi`](network_delay_time_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
