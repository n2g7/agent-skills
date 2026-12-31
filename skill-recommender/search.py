#!/usr/bin/env python3
"""Rank skills in _catalog/skills-index.json by keyword match. Agent-neutral.

  python3 skill-recommender/search.py python cli          # top 15
  python3 skill-recommender/search.py -n 30 react testing
"""
import json, os, re, sys

args = sys.argv[1:]
n = 15
if len(args) >= 2 and args[0] == "-n":
    n, args = int(args[1]), args[2:]
terms = []
for t in args:
    if t.strip():
        terms.extend(x for x in re.split(r"[-_/\s]+", t.lower()) if x)
if not terms:
    sys.exit(__doc__)

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data = json.load(open(os.path.join(root, "_catalog", "skills-index.json")))


def words(s):
    return set(re.findall(r"[a-z0-9+#.]+", s.lower()))


scored = []
for s in data["skills"]:
    idw = set(re.split(r"[-_/]", s["id"].lower()))
    dw = words(s.get("description", ""))
    score = sum(3 * (t in idw) + (t in dw) for t in terms)
    score += 2 * all(t in idw | dw for t in terms)  # bonus: matches every term
    if score:
        scored.append((score, s))
scored.sort(key=lambda x: (-x[0], x[1]["id"]))
for score, s in scored[:n]:
    print(f"{s['id']}  [{s.get('category','')}]  {s.get('description','')[:160]}")
print(f"-- {len(scored)} matches of {data['total']} skills; open one via its 'path' in _catalog/skills-index.json (<root>/<path>/SKILL.md)")
