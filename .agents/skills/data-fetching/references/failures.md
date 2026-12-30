# Data failures

| Failure in production | Prevention | Proof |
|---|---|---|
| Slow older response overwrites newer one | Key by all inputs; pass the abort signal | Delay the first response in a test |
| Double click creates two records | Disable while pending; idempotency key checked by server | Fire the mutation twice |
| Screen shows old data after a save | Invalidate every key that includes the record | Save then visit list and detail |
| Rollback erases another in-flight change | Cancel queries; invalidate after the last mutation settles | Two quick toggles, one failing |
| Endless spinner | Request timeout and error state | Block the endpoint |
| Retry storm on 4xx or outage | Retry reads on network, 429 and 5xx only, capped | Return 404 and 500 |
| Expired session loops | One shared refresh, then sign out | Expire the token |
