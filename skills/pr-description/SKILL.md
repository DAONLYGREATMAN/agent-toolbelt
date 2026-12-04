---
name: pr-description
description: Generate a pull request title and description from the branch's commits and diff. Use when the user asks to write, draft, or improve a PR description.
---

# PR description

## Steps

1. Determine the base branch (`git remote show origin`, usually `main`). Run `git log --oneline base..HEAD` and `git diff base...HEAD --stat`, then read the important hunks.
2. If the repo has `.github/pull_request_template.md`, use its headings exactly.
3. Otherwise write:

```
## What
<1-3 sentences: the change from a reviewer's point of view>

## Why
<the problem, link to issue: Closes #123>

## How
<key design decisions, anything non-obvious, alternatives rejected>

## Testing
<exact commands run and manual checks; say if something is untested>

## Risks / rollout
<breaking changes, migrations, flags, performance impact; or "None">

## Screenshots
<only for UI changes>
```

## Rules

- Title: imperative, under 72 chars, same style as recent merged PRs.
- Explain intent, not a file-by-file listing.
- Call out the files a reviewer should read first.
- Never claim tests passed unless you ran them.
- Flag unrelated changes included in the branch.
- Output markdown only; do not open the PR unless asked.
