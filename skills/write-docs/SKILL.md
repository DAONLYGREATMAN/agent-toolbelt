---
name: write-docs
description: Write or improve developer documentation (README, how-to, API reference, docstrings) that is accurate and verified against the code. Use when asked to document a project, module or function.
---

# Write docs

## Steps

1. **Identify the reader and the job**: who reads this and what are they trying to do (install, call the API, contribute)? Write for that person only.
2. **Read the code, don't guess.** Every command, flag, parameter and default you document must be checked in the source or by running it.
3. **Choose the right shape:**
   - README: one-line pitch, why it exists, quick start (copy-paste, works in under 2 minutes), usage example, links.
   - How-to: numbered steps toward one goal.
   - Reference: exhaustive and terse, one entry per symbol with parameters, return, errors, example.
   - Docstring: what it does, args, returns, raises; one example if non-obvious.
4. **Lead with an example.** A runnable snippet beats a paragraph.
5. **Run what you wrote.** Execute the quick start commands in a clean directory if possible. Fix anything that fails.
6. **Edit ruthlessly**: short sentences, active voice, consistent terms, no filler ("simply", "just", "easy"), no claims you did not verify.

## Checklist before finishing

- [ ] All code blocks tested or marked as illustrative
- [ ] Prerequisites and versions listed
- [ ] Links resolve
- [ ] No stale names after recent renames
- [ ] Matches the project's existing docs tone
