---
name: changelog-entry
description: Write user-facing changelog entries in Keep a Changelog format from commits or a diff. Use when preparing a release or when a change needs a CHANGELOG.md line.
---

# Changelog entry

## Steps

1. Find the range: last tag (`git describe --tags --abbrev=0`) to `HEAD`. Run `git log --no-merges --pretty='%h %s' <tag>..HEAD`.
2. Read the existing `CHANGELOG.md` to match its tone and format. If none exists, use [Keep a Changelog](https://keepachangelog.com) with an `## [Unreleased]` section.
3. Sort changes into: **Added**, **Changed**, **Deprecated**, **Removed**, **Fixed**, **Security**.
4. Write each entry for the *user*, not the developer: what they can now do or what stopped breaking. Reference PR/issue numbers.
5. Drop noise: refactors, CI tweaks, typo fixes, dependency bumps (unless security-relevant or user-visible).
6. Put **breaking changes** first, with a one-line migration instruction.
7. If proposing a version, apply SemVer: breaking -> major, features -> minor, fixes only -> patch.

## Example

```
## [1.4.0] - 2026-03-02
### Added
- `--json` flag for machine-readable output (#212)
### Fixed
- Crash when the config file is empty (#208)
```

Insert the entry into the file only if asked; otherwise print it.
