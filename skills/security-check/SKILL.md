---
name: security-check
description: Audit code or a diff for common security vulnerabilities (injection, authz gaps, secrets, unsafe deserialization, SSRF, path traversal) and report exploitable issues with fixes. Use when asked for a security review or before shipping code that handles untrusted input.
---

# Security check

## Steps

1. **Map the attack surface.** Find where untrusted data enters: HTTP handlers, CLI args, file uploads, webhooks, message queues, environment, database content written by users.
2. **Trace each input to its sinks.** Check for:
   - SQL/NoSQL/command/LDAP injection: string concatenation into queries or shell calls. Fix: parameterized queries, argument arrays, no `shell=True`.
   - XSS: unescaped output into HTML/JS. Fix: contextual escaping, framework templating, CSP.
   - Path traversal: user-controlled paths. Fix: resolve and verify the path stays inside an allowed root.
   - SSRF: user-controlled URLs fetched server-side. Fix: allowlist hosts, block private ranges.
   - Unsafe deserialization: `pickle`, `yaml.load`, Java object streams on untrusted data.
   - Authn/authz: missing checks, IDOR (object ids not tied to the caller), client-side-only enforcement.
   - Secrets: keys, tokens, passwords in code, logs, test fixtures, git history (`git log -S`).
   - Crypto: homemade crypto, MD5/SHA1 for passwords, static IVs, non-constant-time comparison.
   - Dependencies: run the ecosystem audit (`npm audit`, `pip-audit`, `cargo audit`, `govulncheck`) if available.
3. **Confirm exploitability.** For each finding, describe how an attacker would trigger it. Drop findings you cannot justify.
4. **Never print real secrets** in your report; show the first 4 characters at most and recommend rotation.

## Output

```
[SEVERITY: Critical|High|Medium|Low] <title>
Location: path:line
Attack: <how it is exploited>
Fix: <specific code-level change>
```

End with a short list of what you checked and what was out of scope.
