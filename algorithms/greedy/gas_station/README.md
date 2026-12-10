# Gas station in Miri

A circular route has n stations. At each one a car can take on some fuel,
and driving from it to the next station, the one after it in the list (the
last station leads back to the first), costs some fuel. The car starts with
an empty tank at a station of your choice and must visit every station in
order and come back. From which station can it start?

Define `Station`, holding the `fuel` taken on there and the `cost` of
driving on to the next station, and write `circuit_start(stations)`, which
returns the index of a station from which the car can drive the whole way
round, or `None` when there is none.

- The tank has no limit, and it may run exactly empty on arriving at a
  station, but never below empty on the way.
- When several stations work, return the first of them.
- A route with no stations has no start: `None`.
- Fuel 1, 2, 3, 4, 5 with costs 3, 4, 5, 1, 2 starts at index 3.
- Find it in one pass over the stations: O(n) time and O(1) extra space.
- The caller's list is left as it was.

---

Solution: [`gas_station.mi`](gas_station.mi) · Tests: [`gas_station_test.mi`](gas_station_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
