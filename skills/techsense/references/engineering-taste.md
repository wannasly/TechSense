# Engineering taste

Use this when two implementations both appear correct. Prefer the one with fewer ways to become inconsistent. Walk a future change through both designs.

| Smell | Better default | When to keep the extra mechanism |
| --- | --- | --- |
| Component copies server data into a second store | Derive the view from the owner | Editable drafts need explicit conflict and discard behavior |
| New repository, service and factory for one query | Put the query next to its existing peers | A real transaction boundary or multiple backends justify a seam |
| Catch-all returns an empty list | Separate empty, unavailable and unauthorized | Best-effort decoration may disappear if observable elsewhere |
| Retry on any error | Classify transient failures and cap work | Unknown write outcome requires reconciliation or idempotency first |
| Sleep to fix ordering | Wait for the observable state with a deadline | Deliberate backoff is a timing policy |
| Mock mirrors implementation | Assert the caller-visible effect across the failing boundary | Isolate unavailable external systems at their adapter |
| Cache added for speed | Measure a representative cold and warm request | Define expiry, invalidation and ownership before retaining data |

## A concrete choice

A user edits a setting while a previous save is pending. Disabling the button prevents another click but does not stop an old response overwriting a newer edit. If edits must remain live, track the submitted revision and apply the response only to that revision. If the server can reorder writes, protect the server update too. Test by completing requests in reverse order. If the product deliberately serializes edits, a single pending state may suffice.

Before shipping, look for a branch that hides failures, a second writer, an untested default and a dependency added for a trivial operation. Resolve findings relevant to the change. Avoid unrelated cleanup.
