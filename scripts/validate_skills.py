#!/usr/bin/env python3
"""Validate every skill folder. Exits non-zero with readable errors.

Checks:
  * skills/<folder>/SKILL.md exists
  * frontmatter has `name` and `description`
  * `name` is kebab-case and equals the folder name
  * description is 20-1024 characters
  * body is not empty
  * rule.mdc exists and is in sync with SKILL.md
"""
import sys
from skilllib import skill_dirs, split_frontmatter, render_cursor_rule, NAME_RE

errors = []


def err(skill, msg):
    errors.append(f"skills/{skill}: {msg}")


dirs = skill_dirs()
if not dirs:
    errors.append("no skills found in skills/")

for d in dirs:
    f = d / "SKILL.md"
    if not f.exists():
        err(d.name, "missing SKILL.md")
        continue
    try:
        meta, body = split_frontmatter(f.read_text(encoding="utf-8"))
    except ValueError as e:
        err(d.name, f"SKILL.md: {e}")
        continue
    for key in ("name", "description"):
        if not meta.get(key):
            err(d.name, f"frontmatter is missing required key '{key}'")
    name = meta.get("name", "")
    if name and not NAME_RE.match(name):
        err(d.name, f"name '{name}' must be kebab-case (a-z, 0-9, hyphens)")
    if name and name != d.name:
        err(d.name, f"name '{name}' must match the folder name '{d.name}'")
    desc = meta.get("description", "")
    if desc and not 20 <= len(desc) <= 1024:
        err(d.name, f"description must be 20-1024 chars (got {len(desc)})")
    if not body.strip():
        err(d.name, "SKILL.md body is empty")
    rule = d / "rule.mdc"
    if not rule.exists():
        err(d.name, "missing rule.mdc (run: python3 scripts/build_cursor_rules.py)")
    elif meta.get("description") and rule.read_text(encoding="utf-8") != render_cursor_rule(meta, body):
        err(d.name, "rule.mdc is out of date (run: python3 scripts/build_cursor_rules.py)")

if errors:
    print("Skill validation failed:\n", file=sys.stderr)
    for e in errors:
        print(f"  - {e}", file=sys.stderr)
    sys.exit(1)
print(f"OK: {len(dirs)} skills validated")
