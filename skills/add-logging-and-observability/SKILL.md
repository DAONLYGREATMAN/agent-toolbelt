---
name: add-logging-and-observability
description: Add or improve structured logs, metrics and traces around important application behavior without creating noisy telemetry or exposing sensitive data. Use when implementing a feature, diagnosing production behavior or improving operational visibility.
---

# Add logging and observability

## Steps

1. **Inspect existing conventions.** Find the project's logger, log format, levels, correlation/trace context, metrics and tracing libraries. Reuse them; do not add a dependency or create a second logging system without approval.
2. **Choose observable events.** Identify meaningful lifecycle boundaries, external calls, state transitions and failure paths. Log decisions that help explain behavior, not every line or every variable.
3. **Use structured, contextual logs.** Prefer named fields over interpolated prose. Include a stable operation name, relevant non-sensitive resource identifier, outcome, duration and correlation/request ID when available. Use existing severity conventions.
4. **Protect sensitive data.** Never log passwords, tokens, API keys, session cookies, authorization headers, private keys, full request bodies or unnecessary personal data. Sanitize untrusted strings to prevent log injection and cap potentially large fields.
5. **Add metrics only for actionable questions.** Prefer bounded-cardinality counters, error rates and latency histograms for important operations. Never use user IDs, request IDs, raw URLs or arbitrary exception text as metric labels.
6. **Trace boundaries, not every function.** Reuse current trace context across service boundaries. Avoid duplicate spans, high-volume spans for trivial helpers and recording secrets or sensitive payloads as attributes.
7. **Keep behavior safe.** Logging failures must not break the application. Avoid synchronous network logging on critical paths. Respect sampling, retention and existing opt-out controls.
8. **Verify.** Run relevant tests and inspect captured output to confirm useful fields are present and sensitive values are absent. Add or update tests for redaction and important emitted events where practical.

## Output

Summarize the events instrumented, log fields/metrics/traces added, sensitive fields deliberately excluded, and how to verify them. List tests and commands run; call out any telemetry backend or production behavior not verified.
