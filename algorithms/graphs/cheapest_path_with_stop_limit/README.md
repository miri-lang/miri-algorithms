# Cheapest flights within K stops in Miri

Cheapest flights within K stops asks for the least total price of a journey
between two cities that makes at most `K` stops, where a stop is any flight
after the first. The cheapest journey overall may take more stops than the
traveller allows, and a journey with fewer stops may cost more. It is the
shortest path problem with a limit on the number of edges used, a common
variant in airline route search. The answer is found with the Bellman-Ford
method, run for `K + 1` rounds.

The network is given as adjacency lists of flights: `flights[c]` is the list
of flights leaving city `c`, and the cities are numbered `0` to
`flights.length() - 1`. Each flight is a `Flight` with two fields: `arrival`,
the city it flies to, and `price`, a whole number. Several flights between the
same two cities are allowed.

Define the `Flight` struct and write
`cheapest_price(flights, source, destination, max_stops)`. It returns the
least total price of a journey from `source` to `destination` that makes at
most `max_stops` stops, or `None` when no such journey exists. A journey of
`k` stops is one of at most `k + 1` flights, so with no stops only direct
flights count. A journey from a city to itself costs `0`. A negative
`max_stops` stops the program.

The algorithm runs in O((`max_stops` + 1) × F) time for F flights.

---

Solution: [`cheapest_path_with_stop_limit.mi`](cheapest_path_with_stop_limit.mi) · Tests: [`cheapest_path_with_stop_limit_test.mi`](cheapest_path_with_stop_limit_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
