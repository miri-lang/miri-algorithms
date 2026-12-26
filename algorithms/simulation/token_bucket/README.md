# Token bucket in Miri

A token bucket is a rate limiter: it lets a short burst of requests through and
then holds them to a steady rate. The bucket holds up to `capacity` tokens and
gains `tokens_per_second` of them as time passes, never more than it can hold.
A request for tokens is allowed when the bucket holds enough, and those tokens
are taken out. Otherwise the request is refused and the bucket keeps what it
has. The task is to write the bucket in the Miri programming language.

Time is passed in, as whole milliseconds, and the bucket never reads a clock.
The same requests at the same times always give the same answers.

Write the following.

- `new_bucket(capacity, tokens_per_second, now_ms)` returns a full bucket whose
  clock starts at `now_ms`. It returns `Result.Err` when `capacity` is below 1
  or `tokens_per_second` is negative. A rate of 0 means the bucket never
  refills.
- `refill(bucket, now_ms)` returns the bucket brought up to `now_ms`: the tokens
  gained since its last update, capped at the capacity. It returns
  `Result.Err` when `now_ms` is before that last update.
- `try_acquire(bucket, tokens, now_ms)` refills the bucket to `now_ms`, then
  returns `Result.Ok` with the bucket and whether the request was allowed. An
  allowed request takes its tokens out. A refused request changes nothing but
  the refill, so the tokens gained so far are kept. It returns `Result.Err`
  when `tokens` is below 1, when it is more than the capacity (no refill could
  meet it), or when `now_ms` is before the bucket's last update.

Tokens are kept in thousandths of a token. At `tokens_per_second`, the bucket
gains exactly that many thousandths per millisecond, so a rate of three tokens
a second gives one token every 333 and a third milliseconds without rounding
any fraction away.

The cost of one request is O(1).

---

Solution: [`token_bucket.mi`](token_bucket.mi) · Tests: [`token_bucket_test.mi`](token_bucket_test.mi) · Part of [Miri Algorithms](../../../README.md), algorithms and data structures in the [Miri programming language](https://miri-lang.org).
