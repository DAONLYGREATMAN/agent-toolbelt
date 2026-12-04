---
name: systematic-debugging
description: Find the root cause of a bug using a reproduce-isolate-hypothesize-verify loop instead of guessing. Use when the user reports an error, failing test, crash, or unexpected behavior.
---

# Systematic debugging

Do not change code until you can explain the cause.

## Loop

1. **Reproduce.** Get the exact failing command, input and error message. Run it yourself. If you cannot reproduce, say so and gather more data (versions, env, logs) rather than guessing.
2. **Read the evidence.** Read the full stack trace/error bottom to top. Identify the first frame in code the user owns.
3. **Isolate.** Shrink the failure: smallest input, smallest test, `git bisect` if it used to work. Note what changed recently (`git log -p -n 5 -- <file>`).
4. **Hypothesize.** Write 2-3 candidate causes ranked by likelihood. For each, name the observation that would confirm or kill it.
5. **Verify.** Test the top hypothesis with the cheapest probe: a log line, a debugger breakpoint, a one-off script, an assertion. Change one thing at a time.
6. **Fix the cause, not the symptom.** Avoid wrapping in try/except or adding null-checks unless the invalid state is truly legitimate.
7. **Prove it.** Add a regression test that fails before the fix and passes after. Run the wider suite.
8. **Clean up.** Remove debug prints and temporary scripts.

## Report

```
Symptom: ...
Root cause: ... (file:line)
Why it happened: ...
Fix: ...
Verification: <tests/commands run>
```

If still uncertain after verification, say what is known, what is not, and the next probe.
