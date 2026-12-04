---
name: write-tests
description: Write focused, maintainable unit tests for existing code using the project's own test framework and conventions. Use when asked to add tests, improve coverage, or cover a bug fix.
---

# Write tests

## Steps

1. Discover conventions before writing anything: find the test runner (`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`, ...), an existing test file near the target, and how fixtures/mocks are done. Copy that style.
2. Read the code under test. List its observable behaviors: inputs -> outputs, side effects, errors raised.
3. Build a short test plan as a list before coding. Cover:
   - the main happy path
   - boundaries (empty, zero, one, max, unicode, very large)
   - invalid input and error paths
   - each branch that changes behavior
   - for a bug fix: a test that fails on the old code
4. Write tests that assert behavior, not implementation. Avoid asserting on private helpers or call counts unless the call is the behavior.
5. One concept per test. Name tests as sentences: `rejects_negative_quantity`, `returns_empty_list_when_no_matches`.
6. Mock only at the boundaries (network, clock, filesystem, randomness). Never mock the thing under test.
7. Run the tests. They must pass. Then temporarily break the code (flip a condition) to confirm at least one test fails; revert the break.
8. Make tests deterministic: no sleeps, no reliance on order, no real network.

## Report

State which file(s) you added, the command to run them, and what is intentionally not covered.
