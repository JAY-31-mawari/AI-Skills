# Backend failures

| Failure in production | Prevention | Proof |
|---|---|---|
| Duplicate order or charge | Idempotency key claimed atomically before the side effect | Send the same request concurrently |
| Webhook delivered twice or out of order | Verify signature; store event id; guard state transitions | Replay and reorder events |
| Slow dependency takes everything down | Timeout on every call; bounded concurrency | Make the dependency hang |
| Retry storm | Retry in one layer only, with backoff, jitter and a cap | Count attempts during a forced outage |
| Connection pool exhausted | One pooled client per process; pool size times instances under the database limit | Load test and watch connections |
| Lost updates | Atomic update or version check, not read then write | Concurrent update test |
| Saved but event or sync lost | Outbox table processed by a retrying worker | Kill the process between steps |
| Requests cut off on deploy | Drain on SIGTERM with a deadline | Deploy during load |
| Memory blows up on large data | Paginate and stream | Run with production-sized data |
