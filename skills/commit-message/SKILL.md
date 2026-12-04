---
name: commit-message
description: Write a clear Conventional Commits message from the staged changes. Use when the user asks for a commit message, or before committing.
---

# Commit message

## Steps

1. Run `git diff --staged` (if empty, fall back to `git diff` and say the changes are unstaged). Run `git log -n 10 --oneline` to match the repo's existing style; if the repo does not use Conventional Commits, follow its style instead.
2. Decide the single purpose of the change. If the diff mixes unrelated changes, suggest splitting it and propose the split.
3. Write the message:

```
<type>(<optional scope>): <imperative summary, max 72 chars, no period>

<body: why the change was made and what it does differently, wrapped at 72>

<footer: BREAKING CHANGE: ..., Fixes #123>
```

Types: `feat`, `fix`, `docs`, `refactor`, `perf`, `test`, `build`, `ci`, `chore`, `revert`.

## Rules

- Imperative mood: "add retry on timeout", not "added" or "adds".
- The subject says what; the body says why. Never restate the diff line by line.
- Mention breaking changes explicitly in the footer.
- No emojis unless the repo uses them. No marketing words ("improve", "enhance") without saying what improved.
- Output only the message in a code block, then offer to run `git commit`. Do not commit unless asked.
