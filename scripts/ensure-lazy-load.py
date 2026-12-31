#!/usr/bin/env python3
"""Ensure every SKILL.md has disable-model-invocation: true (on-demand loading only)."""

import os
import re
import sys

SKILLS_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {".git", "_catalog", "scripts", "node_modules", ".venv", "venv"}

LAZY_FLAG = "disable-model-invocation: true"
META_DIRS = {"_catalog", "scripts"}
# Explicit install overrides that must stay model-invocable (FR-013).
# Without this, ensure_lazy() stamps disable-model-invocation: true.
ALLOW_MODEL_INVOCATION = {"resume-ats-review", "skill-recommender"}  # recommender = always-visible finder


def ensure_lazy(path: str) -> bool:
    with open(path, encoding="utf-8") as f:
        content = f.read()
    fm = re.match(r"^---\s*\n(.*?)\n---", content, re.S)
    if fm and re.search(r"^disable-model-invocation:\s*true", fm.group(1), re.M):
        return False  # flag must be in frontmatter, not just mentioned in the body
    m = re.match(r"^---\s*\n", content)
    if not m:
        new = f"---\n{LAZY_FLAG}\n---\n\n{content}"
        with open(path, "w", encoding="utf-8") as f:
            f.write(new)
        return True
    # Insert after opening ---
    new = re.sub(r"^(---\s*\n)", rf"\1{LAZY_FLAG}\n", content, count=1)
    with open(path, "w", encoding="utf-8") as f:
        f.write(new)
    return True


def main() -> int:
    updated = 0
    for root, dirs, files in os.walk(SKILLS_ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith(".")]
        if "SKILL.md" in files:
            leaf = os.path.basename(root)
            first = os.path.relpath(root, SKILLS_ROOT).split(os.sep)[0]
            if first in META_DIRS or leaf in ALLOW_MODEL_INVOCATION:
                continue
            if ensure_lazy(os.path.join(root, "SKILL.md")):
                updated += 1
                print(f"  + {os.path.relpath(root, SKILLS_ROOT)}")
    print(f"\nUpdated {updated} skill(s) with {LAZY_FLAG}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
