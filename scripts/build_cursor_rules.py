#!/usr/bin/env python3
"""Generate skills/<name>/rule.mdc (Cursor rule) from each SKILL.md.

Run after editing any SKILL.md:  python3 scripts/build_cursor_rules.py
"""
from skilllib import skill_dirs, split_frontmatter, render_cursor_rule

for d in skill_dirs():
    meta, body = split_frontmatter((d / "SKILL.md").read_text(encoding="utf-8"))
    (d / "rule.mdc").write_text(render_cursor_rule(meta, body), encoding="utf-8")
    print(f"wrote {d.name}/rule.mdc")
