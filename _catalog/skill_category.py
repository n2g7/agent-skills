#!/usr/bin/env python3
"""Category slug helpers shared by the catalog generator and import scripts."""
from __future__ import annotations

import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SLUG_TO_NAME = json.load(open(os.path.join(HERE, "categories.json"), encoding="utf-8"))
NAME_TO_SLUG = {name: slug for slug, name in SLUG_TO_NAME.items()}
DEFAULT_NAME = "General & Miscellaneous"


def slug_for_name(name: str) -> str:
    return NAME_TO_SLUG.get(name, NAME_TO_SLUG[DEFAULT_NAME])


def categorize(skill_id, name, desc):
    text = f"{skill_id} {name or ''} {desc or ''}".lower()
    rules = [
        ("Azure", [r"\bazure[-_]"]),
        ("AWS", [r"\baws[-_]", r"\bamazon\b"]),
        ("Google Cloud", [r"\bgcp\b", r"\bgoogle[-_]cloud", r"\bfirebase\b"]),
        ("Cloudflare", [r"\bcloudflare\b", r"\bwrangler\b", r"\bdurable[-_]object"]),
        ("AI & LLM", [r"\bcoreai\b", r"\bcore ai\b"]),
        ("DevOps & CI/CD", [r"\bdevops\b", r"\bci[-_/]cd\b", r"\bterraform\b", r"\bkubernetes\b", r"\bdocker\b", r"\bdeploy\b"]),
        ("Security & Pentesting", [r"\bsecurity\b", r"\bpenetration\b", r"\bpentest\b", r"\bxss\b", r"\bburp\b", r"\bowasp\b", r"\bpci\b"]),
        ("SEO & Marketing", [r"\bseo\b", r"\bmarketing\b", r"\bemail[-_]sequence\b", r"\bbrand\b", r"\bcopywriting\b"]),
        ("Automation & Integrations", [r"\bautomation\b", r"\bn8n\b", r"\bmcp\b", r"\bintegration\b"]),
        ("Database", [r"\bdatabase\b", r"\bpostgres\b", r"\bmysql\b", r"\bsupabase\b", r"\bmigration\b", r"\bsql\b"]),
        ("Frontend & UI", [r"\breact\b", r"\bvue\b", r"\btailwind\b", r"\bfrontend\b", r"\bthreejs\b", r"\bshader\b"]),
        ("Mobile", [r"\bexpo\b", r"\bflutter\b", r"\bios\b", r"\bswiftui\b", r"\bmobile\b"]),
        ("Backend & API", [r"\bbackend\b", r"\bapi\b", r"\bgraphql\b", r"\bgrpc\b", r"\bdjango\b", r"\blaravel\b"]),
        ("Languages: Python", [r"\bpython\b", r"[-_]py\b"]),
        ("Languages: TypeScript/JavaScript", [r"\btypescript\b", r"\bjavascript\b", r"[-_]ts\b", r"[-_]js\b"]),
        ("Languages: Go", [r"\bgolang\b", r"[-_]go\b"]),
        ("Languages: Rust", [r"\brust\b", r"[-_]rs\b"]),
        ("Languages: C#/.NET", [r"\bdotnet\b", r"[-_]dotnet\b"]),
        ("Languages: Java/Kotlin", [r"\bjava\b", r"\bkotlin\b"]),
        ("AI & LLM", [r"\bllm\b", r"\blangchain\b", r"\bagent\b", r"\brag\b", r"\bhugging[-_]face\b"]),
        ("Testing & QA", [r"\btest\b", r"\btdd\b", r"\be2e\b", r"\bplaywright\b"]),
        ("Git & Version Control", [r"\bgit\b", r"\bcommit\b", r"\bpull[-_]request\b"]),
        ("Observability & Monitoring", [r"\bobservability\b", r"\bmonitoring\b", r"\bopentelemetry\b", r"\bslo\b"]),
        ("Architecture & Design Patterns", [r"\barchitecture\b", r"\bcqrs\b", r"\bddd\b"]),
        ("Business & Startup", [r"\bstartup\b", r"\bsaas\b", r"\bmvp\b", r"\bkpi\b"]),
        ("Productivity & Workflow", [r"\bworkflow\b", r"\bplanning\b", r"\bskill\b"]),
        ("Apple HIG & Design", [r"\bhig[-_]"]),
        ("Odoo & ERP", [r"\bodoo\b"]),
        ("Blockchain & Web3", [r"\bweb3\b", r"\bsolidity\b", r"\bdefi\b"]),
        ("Data & Analytics", [r"\banalytics\b", r"\bdashboard\b"]),
        ("Game Development", [r"\bgame\b", r"\bminecraft\b"]),
        ("Media & Creative", [r"\bvideo\b", r"\baudio\b", r"\bremotion\b"]),
        ("Legal & Compliance", [r"\bcompliance\b", r"\bgdpr\b", r"\bprivacy\b"]),
        ("Cursor & IDE", [r"\bcursor\b", r"\bdevcontainer\b"]),
    ]
    for cat, patterns in rules:
        if any(re.search(p, text) for p in patterns):
            return cat
    return "General & Miscellaneous"


def slug_for_skill(skill_dir: str) -> str:
    """Classify an on-disk skill folder into a category slug (for import scripts)."""
    md = os.path.join(skill_dir, "SKILL.md")
    text = open(md, encoding="utf-8", errors="replace").read(8000) if os.path.isfile(md) else ""
    name = desc = cat = None
    m = re.match(r"^---\s*\n(.*?)\n---", text, re.S)
    if m:
        for line in m.group(1).split("\n"):
            if line.startswith("catalog_category:"):
                cat = line.split(":", 1)[1].strip().strip('"').strip("'")
            elif line.startswith("name:"):
                name = line.split(":", 1)[1].strip().strip('"').strip("'")
            elif line.startswith("description:"):
                desc = line.split(":", 1)[1].strip().strip('"').strip("'")
    if cat in NAME_TO_SLUG:
        return NAME_TO_SLUG[cat]
    return slug_for_name(categorize(os.path.basename(os.path.normpath(skill_dir)), name, desc))


if __name__ == "__main__":
    import sys

    print(slug_for_skill(sys.argv[1]))
