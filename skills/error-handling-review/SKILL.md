---
name: error-handling-review
description: Review code for swallowed failures, unsafe retries, missing timeouts and unclear error propagation. Use when reviewing error paths, network or database calls, background jobs, or reliability-sensitive changes.
---

# Error handling review

## Steps

1. **Trace failure paths.** Read the changed code and its callers. Identify external operations, parsing, resource acquisition, transactions and asynchronous boundaries where failures can occur.
2. **Find swallowed errors.** Check empty or overly broad catch/except blocks, ignored error return values, logging without propagation, fallback values that hide failure, and promises/tasks whose rejection is unobserved. Confirm whether suppression is intentional and documented before flagging it.
3. **Check retry safety.** For each retry, verify a transient failure is plausible, attempts are bounded, backoff is used, and cancellation is respected. Check whether the operation is idempotent or protected by an idempotency key before recommending retries. Do not retry validation, authorization or other permanent failures.
4. **Check timeouts and resource limits.** Confirm network, database, subprocess and lock waits have appropriate deadlines. Check that timeout and cancellation paths release resources.
5. **Check cleanup and consistency.** Inspect cleanup/finalization paths, temporary files, locks, connections and transaction rollback. Ensure partial failure cannot leave state inconsistent or report success before a durable commit.
6. **Check error quality and privacy.** Errors should preserve actionable context and causal chains without leaking credentials, tokens, personal data, SQL parameters or internal stack traces to untrusted callers.
7. **Verify behavior.** Use focused tests for the failure path, retry exhaustion, cancellation and cleanup where relevant. Run the project's relevant test and lint commands. Do not claim an error path is covered unless a test or direct check demonstrates it.

## Output

List findings as **severity, file:line, failure scenario, impact, evidence and minimal fix**. Separate confirmed defects from resilience suggestions. End with tests run and any failure paths that remain unverified.
