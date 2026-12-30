# Release failures

| Failure in production | Prevention | Proof |
|---|---|---|
| Crash from a missing variable | Startup validation | Start with it unset |
| Cannot roll back | Backward compatible migrations | Run previous version after migrating |
| Outage found by users | Alerts on symptoms | Trigger a test error |
| Open tabs break | Keep previous assets; version-tolerant API | Old client against new server |
