---
name: api-design-review
description: Review REST or GraphQL API changes for consistency, compatibility, security boundaries and client usability. Use before merging API changes or when asked to review an endpoint, schema or API contract.
---

# API design review

## Steps

1. **Map the contract.** Read the changed routes, schemas, handlers and API documentation. Find existing conventions for naming, pagination, errors, authentication and versioning before judging the change.
2. **Compare old and new contracts.** Inspect the base-branch version and identify removed or renamed fields, changed types, altered defaults, new required parameters, enum narrowing and response-shape changes. Treat each as potentially breaking; check actual client compatibility before assigning severity.
3. **Check HTTP and GraphQL semantics.**
   - Use status codes consistently; distinguish validation, authentication, authorization, missing resources and server failures.
   - Check idempotency and retry behavior for mutations; require an idempotency mechanism where duplicate requests could create duplicate effects.
   - Check pagination limits, stable ordering, filtering and cursor behavior for list endpoints.
   - For GraphQL, inspect nullability, field deprecation, resolver authorization and N+1 risks.
4. **Check security and data exposure.** Verify authorization at the resource/object level, validate untrusted inputs, avoid exposing internal errors or sensitive fields, and check that new fields do not bypass existing access controls.
5. **Check operability.** Confirm timeouts, rate limits, request-size limits and useful correlation/error identifiers where relevant. Avoid proposing infrastructure not used by the project.
6. **Validate findings.** Trace each concern to the contract or implementation. Do not call a change breaking without naming the affected caller and the exact incompatibility. Run focused schema, contract or API tests when available.
7. **Suggest the smallest compatible fix.** Prefer additive changes, explicit deprecation periods and consistent existing conventions. Do not redesign unrelated endpoints.

## Output

For each finding report severity, endpoint/field, evidence, affected client behavior and a concrete fix. End with **Verdict: approve / approve with follow-ups / changes requested**, plus tests run and unverified areas. If no issues are found, say so and state the compatibility checks performed.
