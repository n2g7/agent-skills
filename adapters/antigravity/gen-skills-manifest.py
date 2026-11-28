#!/usr/bin/env python3
"""Generate Antigravity (agy) discovery manifests for this skills library.

agy scans a skills folder one level deep, so nested skills (design-it/*,
super-code/*, ...) need extra entries. A folder that has its own SKILL.md is
treated as a single skill, so its children are listed one by one.

  python3 adapters/antigravity/gen-skills-manifest.py            # writes .agents/skills.json (repo-relative)
  python3 adapters/antigravity/gen-skills-manifest.py --global   # prints a personal manifest with absolute paths
                                                                 # for ~/.gemini/config/skills.json (merge by hand)
"""
import glob, json, os, sys

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)
parents = sorted({p.split("/")[0] for p in glob.glob("*/*/SKILL.md")})


def entries(base):
    join = (lambda p: os.path.join(base, p) if p != "." else base) if base else (lambda p: p)
    out = [{"path": join(".")}]
    for p in parents:
        if os.path.isfile(os.path.join(p, "SKILL.md")):
            # A folder with its own SKILL.md is loaded as ONE skill, so list
            # each nested child as a single-skill entry instead.
            out += [{"path": join(c.rsplit("/", 1)[0])} for c in sorted(glob.glob(f"{p}/*/SKILL.md"))]
        else:
            out.append({"path": join(p)})
    return out


if "--global" in sys.argv:
    print(json.dumps({"entries": entries(REPO)}, indent=2))
else:
    os.makedirs(".agents", exist_ok=True)
    with open(".agents/skills.json", "w") as f:
        json.dump({"entries": entries(None)}, f, indent=2)
        f.write("\n")
    print(f"wrote .agents/skills.json: {len(entries(None))} entries")
