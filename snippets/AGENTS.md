# AGENTS.md starter snippets

Copy the blocks you want into your project's `AGENTS.md` (or `CLAUDE.md`). Edit the bracketed parts.

## Project basics

```markdown
## Project
- Language/runtime: [e.g. TypeScript, Node 22]
- Install: `[npm ci]`
- Test: `[npm test]` (run before declaring any task done)
- Lint/format: `[npm run lint]`
- Entry points: `[src/index.ts]`
```

## Working agreement

```markdown
## How to work here
- Read the relevant code before editing. Do not guess APIs; check the source.
- Make the smallest change that solves the problem. No unrelated refactors.
- Run the tests and linter after changes and report the actual result.
- If a request is ambiguous and the wrong guess is costly, ask one clear question first.
- Never commit secrets. Never run destructive commands (`rm -rf`, `git push --force`, DB drops) without asking.
```

## Commits and PRs

```markdown
## Git
- Conventional Commits (`feat:`, `fix:`, `docs:` ...), imperative, <= 72 chars.
- One logical change per commit. Do not commit unless asked.
- PR descriptions explain why, how it was tested, and risks.
```

## Code style

```markdown
## Style
- Follow existing patterns in the surrounding files.
- Prefer clear names over comments; comment only the "why".
- Handle errors explicitly; do not swallow exceptions.
- New behavior needs a test; bug fixes need a regression test.
```
