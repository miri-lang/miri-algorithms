# Sieve of Eratosthenes

Write `primes_up_to(limit)`, which returns every prime number not greater
than `limit`, in ascending order, using the sieve of Eratosthenes.

- A limit below 2, negative limits included, gives an empty list.
- Crossing out the multiples of a prime starts at its square.
- The running time is O(n log log n).
