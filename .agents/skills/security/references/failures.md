# Security failures

| Failure in production | Prevention | Proof |
|---|---|---|
| User reads another user's record by changing an id | Ownership check in the query | Request with a second user's token |
| Privilege escalation through extra fields | Allow list of writable fields | Send role in the body |
| Service key in the browser | Server only | Search the built bundle |
| Credential stuffing or cost abuse | Rate limits and quotas | Burst test |
| Script injection | Escape output, sanitise HTML, content security policy | Payload in every text field |
| Prompt injection triggers an action | Permissions enforced in code; confirm risky actions | Hostile document test |
