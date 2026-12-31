#!/usr/bin/env python3
"""One-time migration: move every skill into skills/<category-slug>/<skill-id>/.

Usage:
  python3 scripts/reorg_by_category.py --dry-run
  python3 scripts/reorg_by_category.py --apply
"""
from __future__ import annotations

import json
import os
import sys
import urllib.request
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
INDEX = REPO / "_catalog" / "skills-index.json"
UPSTREAM_URL = (
    "https://raw.githubusercontent.com/sickn33/agentic-awesome-skills/main/skills_index.json"
)
CATS = json.loads((REPO / "_catalog" / "categories.json").read_text(encoding="utf-8"))
NAME_TO_SLUG = {v: k for k, v in CATS.items()}
GENERAL = "General & Miscellaneous"
KEEP = {
    "skills", "docs", "_catalog", "_security", "scripts", "adapters", "skill-recommender",
    ".agents", ".cursor", ".hermes", ".git",
}

# Upstream tag -> our category. Moves 1,494 General & Miscellaneous skills,
# leaving 841 (including 750 with no upstream id and the unmapped tags:
# programming-languages, health, development, lifestyle, science, education,
# embedded-systems).
TAG_MAP = {
    "security": "Security & Pentesting",
    "security-operations": "Security & Pentesting",
    "application-security": "Security & Pentesting",
    "identity-access": "Security & Pentesting",
    "privacy-compliance": "Legal & Compliance",
    "legal": "Legal & Compliance",
    "seo": "SEO & Marketing",
    "marketing": "SEO & Marketing",
    "social-media": "SEO & Marketing",
    "market-research": "SEO & Marketing",
    "conversion-optimization": "SEO & Marketing",
    "3d-modeling": "Media & Creative",
    "design": "Media & Creative",
    "animation": "Media & Creative",
    "writing": "Media & Creative",
    "video": "Media & Creative",
    "graphic-design": "Media & Creative",
    "images": "Media & Creative",
    "audio": "Media & Creative",
    "presentation-processing": "Media & Creative",
    "communication": "Media & Creative",
    "document-processing": "Productivity & Workflow",
    "documentation": "Productivity & Workflow",
    "knowledge-management": "Productivity & Workflow",
    "productivity": "Productivity & Workflow",
    "desktop": "Productivity & Workflow",
    "developer-tools": "Productivity & Workflow",
    "spreadsheet-processing": "Productivity & Workflow",
    "skill-authoring": "Productivity & Workflow",
    "frontend": "Frontend & UI",
    "accessibility": "Frontend & UI",
    "game-development": "Game Development",
    "code-quality": "Testing & QA",
    "debugging": "Testing & QA",
    "testing": "Testing & QA",
    "test-automation": "Testing & QA",
    "agent-orchestration": "AI & LLM",
    "agent-tooling": "AI & LLM",
    "llm-development": "AI & LLM",
    "ai-agents": "AI & LLM",
    "ai-ml": "AI & LLM",
    "memory": "AI & LLM",
    "agent-evaluation": "AI & LLM",
    "mcp": "AI & LLM",
    "operations": "DevOps & CI/CD",
    "devops": "DevOps & CI/CD",
    "cloud": "DevOps & CI/CD",
    "containers": "DevOps & CI/CD",
    "reliability": "DevOps & CI/CD",
    "finance": "Business & Startup",
    "accounting": "Business & Startup",
    "business": "Business & Startup",
    "human-resources": "Business & Startup",
    "sales": "Business & Startup",
    "project-management": "Business & Startup",
    "product": "Business & Startup",
    "supply-chain": "Business & Startup",
    "ecommerce": "Business & Startup",
    "career-jobs": "Business & Startup",
    "customer-support": "Business & Startup",
    "research": "Product Management",
    "data-engineering": "Data & Analytics",
    "analytics": "Data & Analytics",
    "data-science": "Data & Analytics",
    "geospatial": "Data & Analytics",
    "web-scraping": "Data & Analytics",
    "database": "Database",
    "version-control": "Git & Version Control",
    "architecture": "Architecture & Design Patterns",
    "mobile": "Mobile",
    "blockchain": "Blockchain & Web3",
    "backend": "Backend & API",
    "api-integration": "Backend & API",
    "automation": "Automation & Integrations",
    "browser-automation": "Automation & Integrations",
}


def main() -> int:
    dry = "--dry-run" in sys.argv
    apply_ = "--apply" in sys.argv
    if dry == apply_:
        print("usage: reorg_by_category.py --dry-run | --apply")
        return 2

    data = json.loads(INDEX.read_text(encoding="utf-8"))
    upstream = json.loads(urllib.request.urlopen(UPSTREAM_URL, timeout=60).read().decode("utf-8"))
    tag_by_id = {s["id"]: s.get("category") for s in upstream if s.get("id")}

    plan = []  # (old_rel, new_rel, category)
    leaves: dict[str, str] = {}
    counts: dict[str, int] = {}
    moved_general = 0
    for s in data["skills"]:
        old_rel = s["id"]
        leaf = old_rel.split("/")[-1]
        if leaf in leaves:
            print("DUPLICATE LEAF", leaf, leaves[leaf], old_rel)
            return 1
        leaves[leaf] = old_rel
        cat = s["category"]
        if cat == GENERAL:
            mapped = TAG_MAP.get(tag_by_id.get(old_rel, ""))
            if mapped:
                cat = mapped
                moved_general += 1
        slug = NAME_TO_SLUG.get(cat)
        if not slug:
            print("UNKNOWN CATEGORY", cat, old_rel)
            return 1
        counts[cat] = counts.get(cat, 0) + 1
        plan.append((old_rel, f"skills/{slug}/{leaf}", cat))

    targets = [p[1] for p in plan]
    assert len(set(targets)) == len(targets), "target path collision"
    general_left = sum(1 for p in plan if p[2] == GENERAL)
    print(
        f"skills: {len(plan)} | moved from General: {moved_general} | "
        f"general left: {general_left} | slugs: {len(set(t.split('/')[1] for t in targets))}"
    )
    print("top folders:", sorted(counts.items(), key=lambda kv: -kv[1])[:5])
    assert len(plan) == 6637, len(plan)
    assert general_left == 841, general_left

    if dry:
        print("dry run only; nothing moved")
        return 0

    # Deepest skill ids first, so a parent skill folder that also holds child
    # skills is emptied before it is moved itself.
    plan.sort(key=lambda t: -t[0].count("/"))
    (REPO / "skills").mkdir(exist_ok=True)
    for old_rel, new_rel, _ in plan:
        src = REPO / old_rel
        dst = REPO / new_rel
        if not (src / "SKILL.md").is_file():
            print("MISSING SKILL", old_rel)
            return 1
        dst.parent.mkdir(parents=True, exist_ok=True)
        os.rename(src, dst)

    for entry in sorted(REPO.iterdir(), key=lambda p: p.name):
        if not entry.is_dir() or entry.name in KEEP:
            continue
        for d in sorted((x for x in entry.rglob("*") if x.is_dir()), key=lambda x: -len(x.parts)):
            try:
                d.rmdir()
            except OSError:
                pass
        if entry.exists() and not any(entry.iterdir()):
            entry.rmdir()
        if entry.exists():
            print("LEFTOVER DIR:", entry.name)
            return 1

    print("apply complete; next: git add -A && git status --short | head")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
