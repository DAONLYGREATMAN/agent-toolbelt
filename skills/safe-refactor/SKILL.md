---
name: safe-refactor
description: Restructure code without changing behavior, in small verified steps. Use when asked to refactor, clean up, simplify, rename, extract, or reduce duplication.
---

# Safe refactor

A refactor changes structure, never behavior. If behavior must change, that is a separate commit.

## Steps

1. **Pin behavior.** Run the existing tests and record the result. If the code lacks tests, write characterization tests first (assert current behavior, even if odd).
2. **State the goal** in one sentence (e.g. "split `process_order` into validation, pricing and persistence"). Avoid drive-by changes outside that goal.
3. **Plan small steps.** Each step should leave the code compiling and tests green. Typical moves: rename, extract function, inline, move, replace conditional with polymorphism, remove dead code.
4. **Execute one step at a time.** After each step run the tests/type-checker. If red, revert that step; do not push forward.
5. **Use tooling** for renames and moves (LSP rename, `sed` with review, codemods) instead of hand edits where possible. Search for all usages including strings, configs, docs and tests.
6. **Keep the public interface stable** unless the user approved changing it. If it changes, list every caller updated.
7. **Finish.** Run full tests, linter and formatter. Review `git diff --stat` to confirm no unrelated files changed.

## Report

List the steps taken, the tests run, and anything you noticed but deliberately left alone (so the user can decide).
