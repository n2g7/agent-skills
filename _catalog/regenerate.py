#!/usr/bin/env python3
"""Regenerate the skills catalog from all SKILL.md files in ~/.agents/skills/."""

import os
import re
import json
import sys
from collections import defaultdict

SKILLS_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATALOG_DIR = os.path.join(SKILLS_ROOT, "_catalog")

SKILLS_DIR = os.path.join(SKILLS_ROOT, "skills")
CATEGORY_SLUGS = json.load(
    open(os.path.join(CATALOG_DIR, "categories.json"), encoding="utf-8")
)


def parse_frontmatter(content):
    m = re.match(r"^---\s*\n(.*?)\n---", content, re.DOTALL)
    if not m:
        return None, None, None
    fm = m.group(1)
    name = desc = catalog_category = None
    desc_lines, in_desc = [], False
    for line in fm.split("\n"):
        if line.startswith("catalog_category:"):
            catalog_category = line.split(":", 1)[1].strip().strip('"').strip("'")
            in_desc = False
        elif line.startswith("name:"):
            name = line.split(":", 1)[1].strip().strip('"').strip("'")
            in_desc = False
        elif line.startswith("description:"):
            val = line.split(":", 1)[1].strip()
            if val in (">", "|", ">-", "|-", ">+", "|+"):
                in_desc, desc_lines = True, []
            elif val:
                desc, in_desc = val.strip('"').strip("'"), False
            else:
                in_desc, desc_lines = True, []
        elif in_desc:
            if line and not line[0].isspace() and ":" in line:
                in_desc = False
            else:
                desc_lines.append(line.strip())
    if desc_lines and not desc:
        desc = " ".join(desc_lines)
    return name, desc, catalog_category


def main():
    skills = []
    seen = set()
    for slug, category in sorted(CATEGORY_SLUGS.items()):
        cat_dir = os.path.join(SKILLS_DIR, slug)
        if not os.path.isdir(cat_dir):
            continue
        for dirpath, dirnames, files in os.walk(cat_dir):
            dirnames[:] = [
                d for d in dirnames
                if not d.startswith(".") and d not in ("node_modules", "__pycache__")
            ]
            if "SKILL.md" not in files:
                continue
            rel = os.path.relpath(dirpath, cat_dir).replace(os.sep, "/")
            if rel in seen:
                raise SystemExit(f"duplicate skill id: {rel}")
            seen.add(rel)
            with open(os.path.join(dirpath, "SKILL.md"), encoding="utf-8", errors="replace") as f:
                name, desc, _catalog_category = parse_frontmatter(f.read(8000))
            skills.append({
                "id": rel,
                "name": name or rel.split("/")[-1],
                "description": (desc or "").strip(),
                "category": category,
                "path": f"skills/{slug}/{rel}",
            })

    skills.sort(key=lambda s: (s["category"], s["id"]))
    cats = defaultdict(list)
    for s in skills:
        cats[s["category"]].append(s)

    os.makedirs(CATALOG_DIR, exist_ok=True)
    cat_counts = {k: len(v) for k, v in sorted(cats.items(), key=lambda x: -len(x[1]))}
    with open(os.path.join(CATALOG_DIR, "skills-index.json"), "w") as f:
        json.dump({"total": len(skills), "categories": cat_counts, "skills": skills}, f, indent=2)

    # Keyword index
    kw_index = defaultdict(set)
    stop = {"the", "a", "an", "and", "or", "for", "to", "in", "on", "with", "when", "use", "this", "that", "from", "is", "are", "be", "by", "of", "as", "at", "it", "you", "your", "not", "do", "does"}
    for s in skills:
        tokens = re.findall(r"[a-z0-9][a-z0-9_-]{1,}", f"{s['id']} {s['description']}".lower())
        for t in tokens:
            if len(t) >= 3 and t not in stop:
                kw_index[t].add(s["id"])
    with open(os.path.join(CATALOG_DIR, "keyword-index.json"), "w") as f:
        json.dump({k: sorted(v) for k, v in sorted(kw_index.items())}, f, indent=2)

    # categories.md
    lines = [f"# Skills by Category\n\nTotal: {len(skills)} skills across {len(cats)} categories.\n"]
    for cat in sorted(cats, key=lambda c: (-len(cats[c]), c)):
        lines.append(f"\n## {cat} ({len(cats[cat])})\n")
        for s in cats[cat]:
            desc = (s["description"] or "").replace("\n", " ")
            if len(desc) > 120:
                desc = desc[:117] + "..."
            lines.append(f"- **`{s['id']}`** — {desc}")
    with open(os.path.join(CATALOG_DIR, "categories.md"), "w") as f:
        f.write("\n".join(lines) + "\n")

    # full-index.md
    alpha = sorted(skills, key=lambda s: s["id"].lower())
    flines = [
        "# Full Skills Index (Alphabetical)\n",
        f"{len(skills)} skills.\n",
        "| Skill ID | Category | Description (truncated) |",
        "|----------|----------|-------------------------|",
    ]
    for s in alpha:
        desc = (s["description"] or "").replace("|", "\\|").replace("\n", " ")
        if len(desc) > 120:
            desc = desc[:117] + " "
        flines.append(f"| `{s['id']}` | {s['category']} | {desc} |")
    with open(os.path.join(CATALOG_DIR, "full-index.md"), "w") as f:
        f.write("\n".join(flines) + "\n")

    # _catalog/README.md category table
    readme = [
        "# Skills Catalog Overview\n",
        f"**Total skills:** {len(skills)}  ",
        "**Location:** `skills/<category>/<skill-id>/SKILL.md` (repo root), or the same layout under `~/.agents/skills/` / `.agents/skills/` submodule\n",
        "## How to use this catalog\n",
        "1. **Ask for recommendations** — Use `skill-recommender`: *\"Which skill should I use for X?\"*",
        "2. **Browse by category** — [categories.md](categories.md)",
        "3. **Curated picks** — [top-skills.md](top-skills.md)",
        "4. **Full index** — [full-index.md](full-index.md)",
        "5. **Machine-readable** — [skills-index.json](skills-index.json)",
        "Refresh: `python3 _catalog/regenerate.py`\n",
        "## Category summary\n",
        "| Category | Count | Top examples |",
        "|----------|------:|--------------|",
    ]
    for cat, count in sorted(cat_counts.items(), key=lambda x: -x[1]):
        examples = ", ".join(f"`{s['id']}`" for s in cats[cat][:3])
        readme.append(f"| {cat} | {count} | {examples} |")
    with open(os.path.join(CATALOG_DIR, "README.md"), "w") as f:
        f.write("\n".join(readme) + "\n")

    print(f"Regenerated catalog: {len(skills)} skills, {len(cats)} categories")


if __name__ == "__main__":
    main()
