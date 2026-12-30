# Cases that are commonly missed

| Failure in production | Prevention | Proof |
|---|---|---|
| Only the happy path works | Empty, maximum, invalid and unicode input | Table-driven tests |
| Fails when a dependency does | Timeout, 500 and malformed response | Fake at the network boundary |
| Breaks under repetition | Double submit and replay | Concurrent test |
| Wrong user allowed | Anonymous, wrong owner, wrong role | Integration test per route |
| Dates off by one | Time zones, month end, leap day | Fake clock in two zones |
| Money rounding drift | Integer minor units | Exact value assertions |
