---
name: dependency-upgrade
description: Upgrade a project's dependency (or all outdated ones) safely by reading changelogs, bumping in small batches, and verifying with tests. Use when asked to update, bump, or fix vulnerable dependencies.
---

# Dependency upgrade

## Steps

1. **Baseline.** Run the full test suite, type-check and build. They must be green before you touch anything. If not, report and stop.
2. **List what is outdated** with the ecosystem tool (`npm outdated`, `pip list --outdated`, `cargo outdated`, `go list -u -m all`). Include security advisories if the audit tool is available.
3. **Group by risk.** Patch and minor bumps together; each major bump on its own.
4. **For each major bump**, read the release notes / migration guide and search the codebase for removed or changed APIs before bumping.
5. **Bump, install, run tests, type-check, build.** Fix breakage caused by the upgrade. If a fix gets large, stop and report instead of sprawling.
6. **Commit each group separately** with a message naming the package and versions (`build(deps): bump foo 2.3.1 -> 3.0.0`).
7. **Do not** hand-edit lockfiles; regenerate with the package manager. Do not loosen version ranges just to make things install.

## Report

A table of package, old version, new version, risk, and result. List anything intentionally skipped and why (e.g. blocked by peer dependency).
